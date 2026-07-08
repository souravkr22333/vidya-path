"use client"
import React, { useEffect, useRef, useCallback } from 'react'
import Link from "next/link";
import { useState } from 'react';
import { useAuth } from '@/app/context/AuthContext';
import { Users, LogIn, LogOut, UserPlus } from "@deemlol/next-icons";




function Navbar() {
  const { isAuthenticated, user, token } = useAuth();
 
  const [isOpen , setIsOpen] = useState(false);
  const menuRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (menuRef.current && !menuRef.current.contains(event.target as Node)) {
        setIsOpen(false);
      }
    };

    document.addEventListener('mousedown', handleClickOutside)
    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
    };
  }, []);

  function getMenuClasses(){
    let menuClasses= [];

    if(isOpen){
      menuClasses = [
        "fixed",
        "flex",
         "left-0",
        "insert-0",
        "top-[70px]",
        "bg-gray-200",
        "w-full",
        "p-4",
       "transition-all duration-300",
        "gap-4",
        "flex-col",
        "z-50"

        
      ];
    } else {
      menuClasses.push("hidden",
        "md:flex",
         "transition-all duration-300",
        "gap-4",
        "ml-2"

      );
    }

    return menuClasses.join(" ");
  }
  
  const handlecrossclick =()=>{
    setIsOpen(false)
  }

  const handlelogout=()=>{
    localStorage.removeItem('authToken');
    localStorage.removeItem('authUser');
    window.location.href='/login';
    localStorage.removeItem('isAuthenticated');
  }
  return (
    <>
        <nav className=" w-full" style={{borderBottom:"2px solid gray", height:"70px", display:"flex", alignItems:"center"}}>
            <div className="w-full flex justify-between p-3 ">

              <div className='md:hidden flex items-center '>
               <button >
                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"> 
                     {isOpen?(
                      <path onClick={(e) => {
                
                setIsOpen(false)} } strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M6 18L18 6M6 6l12 12"></path>
                     ):(
                      <path onClick={(e) => {
                
                setIsOpen(true)} }strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M4 6h16M4 12h16m-7 6h7"></path>
                     )}



</svg>
                 </button>
              </div>
              
                <div className="flex items-center ">
                <div className="text-2xl font-bold text-blue-800 ml-5 mr-6">Vidya<span style={{color:"blue"}}>Path</span></div>



                
                <div  ref={menuRef} className={getMenuClasses() } >
                  
                    <Link href="/" className="text-gray-600 hover:text-blue-800 hover-nav" onClick={() => setIsOpen(false)}>Home</Link>
                   
                     {isAuthenticated &&
                     
                     user?.role === 'class_12' ? (
                        <Link href="/Recomendation" className="text-gray-600 hover:bg-transparent hover:text-blue-800 hover-nav" onClick={() => setIsOpen(false)}>Recommendation</Link>
                      ) : (
                        <Link href="/dashboard" className="text-gray-600 bg-transparent hover:text-blue-800 hover-nav" onClick={() => setIsOpen(false)}>Predict</Link>
                      ) } 
                       
                   
                      <Link href="/About" className="text-gray-600 hover:text-blue-800 hover-nav" onClick={() => setIsOpen(false)}>Features</Link>
                      <Link href="/Contact" className="text-gray-600 hover:text-blue-800 hover-nav" onClick={() => setIsOpen(false)}>Contact</Link>
                </div>
                </div>
                <div style={{marginRight:"15px"}}>
              { !isAuthenticated &&  
                <div className='flex  justify-end items-center gap-4' >
                  <Link href="/login" className='btn border p-1 rounded-lg border-gray-500' onClick={() => setIsOpen(false)}>
                  <LogIn size={28} color="blue" /></Link>
               
                <Link href="/register" className="btn  border p-1 rounded-lg border-gray-500 " onClick={() => setIsOpen(false)}><UserPlus size={28} color="blue" /></Link>
                </div>


              } 
              
               { isAuthenticated &&
                   <div style={{display: 'flex', gap: '10px', alignItems: 'center', justifyContent: 'end'}}>
                   
                  <a onClick={handlelogout} className=' btn border p-1 rounded-lg border-gray-500 '><LogOut size={28} color="red" /></a>
                   <Link href="/profile" className=" btn border p-1 rounded-lg border-gray-500" onClick={() => setIsOpen(false)}><Users size={28} color="blue" /></Link>
                </div>
              }
                
                </div>

              
            </div>
        </nav>

    
    </>
  )
}

export default Navbar