const express = require("express");
const app = express();

app.use(express.json());

const taskRoutes = require("./routes/taskRoutes");

app.use("/api", taskRoutes);

app.listen(3000, () => {
    console.log("Server berjalan di port 3000");
});