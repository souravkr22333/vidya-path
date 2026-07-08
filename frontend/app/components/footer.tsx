import React from "react";
import Link from "next/link";
import { FaFacebookF, FaTwitter, FaInstagram, FaLinkedinIn } from "react-icons/fa";

export default function Footer() {
  return (
    <footer className=" footer py-8 mb-auto " >
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 ">
        
        {/* Top Section */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 ">
          
          {/* About Section */}
          <div className="text-center">
            <h2 className="text-lg font-semibold text-white">College Predictor</h2>
            <p className="mt-2 text-sm">
              Helping students make informed decisions about their future by predicting
              the best college options based <br /> on their scores and preferences and providing personalized career recommendations.
            </p>
            
          </div>
          <div className=" md:col-span-2 flex  md:flex-row justify-around items-start md:items-center">
          {/* Quick Links */}
          <div style={{marginLeft:"10px"}} className="text-center md:text-left">
            <h2 className="text-lg font-semibold text-white">Quick Links</h2>
            <div className="mt-2 space-y-2 flex flex-col justify-center items-center md:items-start">
              <Link href="/" className="hover:text-white">Home</Link>
              <Link href="/predict" className="hover:text-white">Predict Colleges</Link>
              <Link href="/about" className="hover:text-white">About Us</Link>
              <Link href="/contact" className="hover:text-white">Contact</Link>
            </div>
          </div>

          {/* Social Media */}
          <div className="text-center">
            <h2 className="text-lg font-semibold text-white">Follow Us</h2>
            <div className="flex  justify-between items-center ">
              <a href="#" aria-label="Facebook" className="hover:text-white m-2 "><FaFacebookF /></a>
              <a href="#" aria-label="Twitter" className="hover:text-white m-2"><FaTwitter /></a>
              <a href="#" aria-label="Instagram" className="hover:text-white m-2"><FaInstagram /></a>
              <a href="#" aria-label="LinkedIn" className="hover:text-white m-2"><FaLinkedinIn /></a>
            </div>
          </div>
        </div>
     </div>

        {/* Divider */}
        <div className=" mt-8 pt-4 text-center text-sm">
          © {new Date().getFullYear()} College Predictor. All rights reserved.
        </div>
      </div>
    </footer>
  );
}
