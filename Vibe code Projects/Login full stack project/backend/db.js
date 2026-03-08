const mongoose = require('mongoose');

mongoose.connect("mongodb://localhost:27017/authProject")
.then(()=>{
    console.log("MongoDB Connected");
    
})
.catch((err)=>{
    console.log(`DB error: ${err}`);
})