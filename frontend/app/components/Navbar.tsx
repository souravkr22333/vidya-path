"use client"
import React from 'react'
import { useEffect } from 'react';


function Navbar() {
  const [isAuthenticated, setIsAuthenticated] = React.useState(false);
  const [active , setActive] = React.useState('home');
  
  useEffect(() => {
    // This will run once when the component mounts
    setIsAuthenticated(localStorage.getItem('isAuthenticated') === 'true');
  }, []);
  
  
  const handlelogout=()=>{
    localStorage.removeItem('authToken');
    localStorage.removeItem('authUser');
    window.location.href='/login';
    localStorage.removeItem('isAuthenticated');
  }
  return (
    <>
        <nav className="bg-white shadow-md" style={{borderBottom:"2px solid black", height:"60px", marginBottom:"20px", display:"flex", alignItems:"center", justifyContent:"center"}}>
            <div className="container mx-auto px-4 py-4 flex justify-between items-center" style={{marginLeft:"10px"}}>
                <div className="flex items-center ">
                <div className="text-2xl font-bold text-blue-800">Vidya<span style={{color:"blue"}}>Path</span></div>
                <div style={{marginLeft:"20px", gap:"15px", display:"flex", alignItems:"center", justifyContent:"center"}}>
                  
                    <a href="/" className="text-gray-600 hover:text-gray-800 ">Home</a>
                   
                    {isAuthenticated &&
                     <a href="/dashboard" className="text-gray-600 hover:text-gray-800">Predict</a>}
                      <a href="/About" className="text-gray-600 hover:text-gray-800 ">Features</a>
                      <a href="/Contact" className="text-gray-600 hover:text-gray-800">Contact</a>
                </div>
                </div>
                <div style={{marginRight:"15px"}}>
              { !isAuthenticated &&  
                <div>
                  <a href="/login">
                  <button className="btn btn-primary">Login</button></a>
               
                <a href="/register" className="btn btn-primary" style={{marginRight:"15px", marginLeft:"15px"}}>Sign Up</a>
                </div>


              } 
              
               { isAuthenticated &&
                   <div>
                  <button onClick={handlelogout} className='btn btn-danger'>Logout</button>
                </div>
              }
                
                </div>

              
            </div>
        </nav>

    
    </>
  )
}

export default Navbar