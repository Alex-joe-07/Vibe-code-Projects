const express = require("express");
const cors = require("cors");
const jwt = require('jsonwebtoken');
require('./db')
const bcrypt = require("bcryptjs")
const User = require("./models/User")



const app = express();

app.use(cors())

// middleware to read JSON from frontend
 app.use(express.json());

// simple route
app.get("/hello", (req, res) => {
    res.json({ message: "Hello Umair, your backend is working 🚀",
         page: "This is the hello page."

    });
});

app.post("/login",(req,res)=>{
   const {email, password} = req.body;
    const correctEmail = "umair@gmail.com";
    const correctPassword = "1234";

    if (!email || !password) {
        return res.status(400).json(
            {
                "success":"failed", 
                "message":"Email aur Password required hai."
            }
        )
    }


    if (email === correctEmail && password === correctPassword) {
        const token = jwt.sign(
            {email:email},    //payload
            "mySecretKey123",   //secret key
            {expiresIn:"1h"}    //token expiry
        );
        return res.status(200).json({
            "success": true,
            "message": "Login Successful",
            'token' :token

        });
    }
    else{
        return res.status(401).json({
            'success': false,
            "message": "Invalid Email or Password"
        });
    }
    
});



app.get('/profile',(req,res)=>{
    const authHeader = req.headers.authorization;
    if (!authHeader) {
        return res.status(401).json(
            {
                message:`Token required.`
            }
        )
    }

    const token = authHeader.split(' ')[1];

    try{
        const decoded = jwt.verify(token, "mySecretKey123");
        res.json({
            message:`Access granted`,
            user: decoded
        })
    }
    catch(err){
        res.status(401).json({
            message : `invalid or expired token`
        })
    }

})







app.post('/signup',async (req,res)=>{
    const {email,password} = req.body;
    const hashedpassword = await bcrypt.hash(password,10)
    const user = new User({
        email:email,
        password:hashedpassword
    })

    await user.save()

    res.json({
        
            message:   ` User created`
        
    })
})



// start server
app.listen(5000, () => {
    console.log("Server is running on port 5000");
});


