import type { ErrorRequestHandler } from "express";

import { ApiError } from "../utils/apiError.js";

export const errorHandler: ErrorRequestHandler = (error, _req, res, _next) => {
    void _next;

    if (error instanceof ApiError) {
        res.status(error.statusCode).json({
            success: false,
            message: error.message,
        });

        return;
    }

    if (error instanceof Error && "type" in error) {
        switch (error.type) {
            case "entity.parse.failed":
                res.status(400).json({
                    success: false,
                    message: "Request body must be a valid JSON object.",
                });
                return;

            case "entity.too.large":
                res.status(413).json({
                    success: false,
                    message: "Request body is too large.",
                });
                return;
        }
    }

    console.error(error);

    res.status(500).json({
        success: false,
        message: "Internal Server Error",
    });
};
