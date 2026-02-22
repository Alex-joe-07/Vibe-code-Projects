const express = require("express");
const cors = require("cors");


const app = express();

app.use(cors())

// middleware to read JSON from frontend
app.use(express.json());

// simple route
app.get("/hello", (req, res) => {
    res.json({ message: "Hello Umair, your backend is working 🚀" });
});

app.post("/login",(req,res)=>{
    console.log(req.body);
    res.json({message:"login data received."});
    
});

// start server
app.listen(5000, () => {
    console.log("Server is running on port 5000");
});