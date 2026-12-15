import assert from "node:assert/strict";
import { once } from "node:events";
import type { AddressInfo } from "node:net";
import { test } from "node:test";

import express from "express";
import session from "express-session";

import { Prisma } from "../src/generated/prisma/client.js";
import { UserRole } from "../src/generated/prisma/enums.js";
import prisma from "../src/lib/prisma.js";
import { errorHandler } from "../src/middleware/error.middleware.js";
import productRouter from "../src/routes/product.routes.js";

test("product deletion conflicts", async (t) => {
    const users = new Map([
        ["owner-a", { id: "owner-a", role: UserRole.OWNER, organizationId: "org-a" }],
        ["owner-b", { id: "owner-b", role: UserRole.OWNER, organizationId: "org-b" }],
    ]);

    const products = new Map([
        [
            "referenced",
            {
                id: "referenced",
                name: "Referenced Product",
                organizationId: "org-a",
            },
        ],
        [
            "unreferenced",
            {
                id: "unreferenced",
                name: "Unreferenced Product",
                organizationId: "org-a",
            },
        ],
        [
            "foreign-product",
            {
                id: "foreign-product",
                name: "Foreign Product",
                organizationId: "org-b",
            },
        ],
    ]);

    const sessions = new Map([
        [
            "session-a",
            {
                id: "session-a",
                productId: "referenced",
                organizationId: "org-a",
            },
        ],
    ]);

    let deleteAttempts = 0;
    let failUnexpectedly = false;

    function stub<T>(target: object, method: string, implementation: T) {
        const original = Reflect.get(target, method);

        assert.ok(Reflect.set(target, method, implementation));

        t.after(() => {
            Reflect.set(target, method, original);
        });
    }

    stub(prisma.user, "findUnique", async ({ where }: { where: { id: string } }) => {
        return users.get(where.id) ?? null;
    });

    stub(prisma.product, "findFirst", async ({ where }: { where: Record<string, unknown> }) => {
        const product = products.get(where.id as string);

        return product?.organizationId === where.organizationId ? { id: product.id } : null;
    });

    stub(prisma.product, "delete", async ({ where }: { where: { id: string } }) => {
        deleteAttempts++;

        if (failUnexpectedly) {
            throw new Error("Simulated unexpected database failure");
        }

        const hasSessions = [...sessions.values()].some(
            (session) => session.productId === where.id
        );

        if (hasSessions) {
            throw new Prisma.PrismaClientKnownRequestError("Foreign key constraint violated", {
                code: "P2003",
                clientVersion: "7.9.1",
            });
        }

        const product = products.get(where.id);

        products.delete(where.id);

        return product;
    });

    const app = express();

    app.use(express.json());

    app.use(
        session({
            secret: "product-test-only-secret",
            resave: false,
            saveUninitialized: false,
        })
    );

    app.post("/test/session/:userId", (req, res) => {
        req.session.userId = req.params.userId;
        res.sendStatus(204);
    });

    app.use("/api/v1/products", productRouter);
    app.use(errorHandler);

    const server = app.listen(0, "127.0.0.1");

    t.after(
        () =>
            new Promise<void>((resolve, reject) => {
                server.close((error) => (error ? reject(error) : resolve()));
                server.closeAllConnections();
            })
    );

    await once(server, "listening");

    const baseUrl = `http://127.0.0.1:${(server.address() as AddressInfo).port}`;

    async function cookieFor(userId: string) {
        const response = await fetch(`${baseUrl}/test/session/${userId}`, {
            method: "POST",
        });

        assert.equal(response.status, 204);

        return response.headers.get("set-cookie")!.split(";")[0];
    }

    async function deleteRequest(productId: string, cookie: string) {
        return fetch(`${baseUrl}/api/v1/products/${productId}`, {
            method: "DELETE",
            headers: { cookie },
        });
    }

    const ownerACookie = await cookieFor("owner-a");
    const ownerBCookie = await cookieFor("owner-b");

    await t.test("referenced product deletion returns 409 and preserves records", async () => {
        const productsBefore = [...products.entries()];
        const sessionsBefore = [...sessions.entries()];
        const attemptsBefore = deleteAttempts;

        const response = await deleteRequest("referenced", ownerACookie);

        assert.equal(response.status, 409);

        assert.deepEqual(await response.json(), {
            success: false,
            message: "Cannot delete a product with associated sessions.",
        });

        assert.equal(deleteAttempts, attemptsBefore + 1);
        assert.deepEqual([...products.entries()], productsBefore);
        assert.deepEqual([...sessions.entries()], sessionsBefore);
    });

    await t.test("unreferenced product can be deleted", async () => {
        const attemptsBefore = deleteAttempts;

        const response = await deleteRequest("unreferenced", ownerACookie);
        const payload = await response.json();

        assert.equal(response.status, 200);
        assert.equal(payload.success, true);
        assert.equal(payload.data.id, "unreferenced");
        assert.equal(products.has("unreferenced"), false);
        assert.equal(deleteAttempts, attemptsBefore + 1);
    });

    await t.test("nonexistent product returns 404 without attempting deletion", async () => {
        const attemptsBefore = deleteAttempts;

        const response = await deleteRequest("missing", ownerACookie);

        assert.equal(response.status, 404);

        assert.deepEqual(await response.json(), {
            success: false,
            message: "Product not found.",
        });

        assert.equal(deleteAttempts, attemptsBefore);
    });

    await t.test("cross-organization deletion returns 404", async () => {
        const attemptsBefore = deleteAttempts;

        const response = await deleteRequest("foreign-product", ownerACookie);

        assert.equal(response.status, 404);

        assert.deepEqual(await response.json(), {
            success: false,
            message: "Product not found.",
        });

        assert.equal(products.has("foreign-product"), true);
        assert.equal(deleteAttempts, attemptsBefore);
    });

    await t.test("unexpected database errors remain HTTP 500", async () => {
        const attemptsBefore = deleteAttempts;

        failUnexpectedly = true;

        try {
            const response = await deleteRequest("foreign-product", ownerBCookie);

            assert.equal(response.status, 500);

            assert.deepEqual(await response.json(), {
                success: false,
                message: "Internal Server Error",
            });

            assert.equal(products.has("foreign-product"), true);
            assert.equal(deleteAttempts, attemptsBefore + 1);
        } finally {
            failUnexpectedly = false;
        }
    });

    await t.test("another organization can delete its own unreferenced product", async () => {
        const attemptsBefore = deleteAttempts;

        const response = await deleteRequest("foreign-product", ownerBCookie);
        const payload = await response.json();

        assert.equal(response.status, 200);
        assert.equal(payload.success, true);
        assert.equal(payload.data.id, "foreign-product");
        assert.equal(products.has("foreign-product"), false);
        assert.equal(deleteAttempts, attemptsBefore + 1);
    });
});
