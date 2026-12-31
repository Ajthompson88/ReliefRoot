import { once } from "node:events";
import type { AddressInfo } from "node:net";
import type { TestContext } from "node:test";
import type { Express } from "express";

/**
 * Starts an isolated HTTP server and registers automatic
 * cleanup with the current test context.
 */
export async function startTestServer(app: Express, t: TestContext): Promise<string> {
    const server = app.listen(0, "127.0.0.1");

    t.after(
        () =>
            new Promise<void>((resolve, reject) => {
                server.close((error) => (error ? reject(error) : resolve()));
                server.closeAllConnections();
            })
    );

    await once(server, "listening");

    return `http://127.0.0.1:${(server.address() as AddressInfo).port}`;
}
