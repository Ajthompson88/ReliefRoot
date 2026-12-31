import assert from "node:assert/strict";

/**
 * Creates an authenticated test session and returns its session cookie.
 */
export async function cookieFor(baseUrl: string, userId: string): Promise<string> {
    const response = await fetch(`${baseUrl}/test/session/${userId}`, {
        method: "POST",
    });

    assert.equal(response.status, 204);

    const cookie = response.headers.get("set-cookie");

    assert.ok(cookie, "Expected an authenticated session cookie");

    return cookie.split(";")[0];
}
