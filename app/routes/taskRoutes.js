const express = require("express");
const router = express.Router();

router.get("/tasks", (req, res) => {
    res.json([
        {
            id: 1,
            judul: "Belajar Backend"
        }
    ]);
});

router.post("/tasks", (req, res) => {
    res.json({
        message: "Task dibuat"
    });
});

router.put("/tasks/:id", (req, res) => {
    res.json({
        message: "Task diupdate"
    });
});

router.delete("/tasks/:id", (req, res) => {
    res.json({
        message: "Task dihapus"
    });
});

module.exports = router;