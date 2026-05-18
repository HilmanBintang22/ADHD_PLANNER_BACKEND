const express = require("express");
const router = express.Router();

const db = require("../config/firebase");

router.get("/tasks", async (req, res) => {
    try {
        const snapshot = await db.collection("tasks").get();

        const tasks = [];

        snapshot.forEach(doc => {
            tasks.push({
                id: doc.id,
                ...doc.data()
            });
        });

        res.json(tasks);

    } catch (error) {
        res.status(500).json({
            error: error.message
        });
    }
});

module.exports = router;