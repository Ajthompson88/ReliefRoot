import assert from "node:assert/strict";
import { once } from "node:events";
import type { AddressInfo } from "node:net";
import { test } from "node:test";

import express from "express";

import { errorHandler } from "../src/middleware/error.middleware.js";
import { ApiError } from "../src/utils/apiError.js";

test("global HTTP error handling", async (t) => {
    const app = express();

    app.use(express.json({ limit: "1kb" }));
    app.post("/test/body", (_req, res) => {
        res.status(200).json({
            success: true,
        });
    });

    app.get("/test/api-error", () => {
        throw new ApiError(404, "Resource not found.");
    });

    app.get("/test/unexpected-error", () => {
        throw new Error("Sensitive internal information.");
    });

    app.get("/test/syntax-error", () => {
        throw new SyntaxError("Unexpected internal syntax error.");
    });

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

    const base = `http://127.0.0.1:${(server.address() as AddressInfo).port}`;
    await t.test("accept valid JSON", async () => {
        const response = await fetch(`${base}/test/body`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ name: "Test" }),
        });

        assert.equal(response.status, 200);

        assert.deepEqual(await response.json(), {
            success: true,
        });
    });
    await t.test("reject malformed JSON", async () => {
        const response = await fetch(`${base}/test/body`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: '{"name":',
        });

        assert.equal(response.status, 400);

        assert.deepEqual(await response.json(), {
            success: false,
            message: "Request body must be a valid JSON object.",
        });
    });
    await t.test("reject oversized JSON", async () => {
        const response = await fetch(`${base}/test/body`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ name: "a".repeat(2048) }),
        });

        assert.equal(response.status, 413);

        assert.deepEqual(await response.json(), {
            success: false,
            message: "Request body is too large.",
        });
    });
    await t.test("preserve custom ApiError responses", async () => {
        const response = await fetch(`${base}/test/api-error`);

        assert.equal(response.status, 404);

        assert.deepEqual(await response.json(), {
            success: false,
            message: "Resource not found.",
        });
    });
    await t.test("handle unexpected errors safely", async () => {
        const response = await fetch(`${base}/test/unexpected-error`);

        assert.equal(response.status, 500);

        assert.deepEqual(await response.json(), {
            success: false,
            message: "Internal Server Error",
        });
    });
    await t.test("handle internal syntax errors safely", async () => {
        const response = await fetch(`${base}/test/syntax-error`);

        assert.equal(response.status, 500);

        assert.deepEqual(await response.json(), {
            success: false,
            message: "Internal Server Error",
        });
    });
});
