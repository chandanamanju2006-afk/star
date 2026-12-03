const express = require('express');
const app=express();
const users=[{id:1,name:"modi",email:"modi@email.com",age:23},
    {id:2,name:"sani",email:"sani@email.com",age:32},
    {id:3,name:"ani",email:"ani@email.com",age:26}];
app.get('/users',(req, res)=>{
    res.json({count:users.length,data:users});
});
app.listen(3000, () =>{
    console.log('server running on http://localhost:3000');
}); 