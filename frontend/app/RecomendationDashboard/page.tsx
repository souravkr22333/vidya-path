'use client'
import React, { useState } from 'react'
import { Brain, Award, BookOpen, ArrowRight } from 'lucide-react'
import Link from 'next/link'

interface CardProps {
  icon: React.ReactNode
  title: string
  desc: string
}

function Card({ icon, title, desc }: CardProps) {
  return (
    <div className="p-6 bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow flex flex-col items-center justify-center">
      <div className="text-indigo-600 mb-2">{icon}</div>
      <h3 className="text-xl font-bold mb-2">{title}</h3>
      <p className="text-slate-600">{desc}</p>
    </div>
  )
}

function page() {
  return (
       <main className="max-w-4xl mx-auto px-6 py-12">
           <div className="text-center animate-in fade-in slide-in-from-bottom-4 duration-700">
            <span className="inline-block px-4 py-1.5 mb-6 text-sm font-semibold text-indigo-700 bg-indigo-50 rounded-full">
              Post-Class 10 Decision Support
            </span>
            <h1 className="text-4xl md:text-6xl font-extrabold mb-6 leading-tight">
              Unlock Your Future <br />
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-violet-600">
                With The Right Stream
              </span>
            </h1>
            <p className="text-lg text-slate-600 mb-10 max-w-2xl mx-auto leading-relaxed">
              Confused between PCM, PCB, Commerce, or Arts? Our AI-driven assessment analyzes your aptitude and interests to suggest the perfect career path.
            </p>

             <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12 items-center">
              <Card  icon={<Brain className="w-6 h-6" />} title="Psychometric Test" desc="Scientifically designed questions." />
              <Card icon={<Award className="w-6 h-6" />} title="Expert Analysis" desc="Data-backed stream suggestions." />
              <Card icon={<BookOpen className="w-6 h-6" />} title="Career Roadmaps" desc="Detailed paths for every choice." />
            </div>

            <div>
                 <Link href="/Recomendation" className="btn-primary ">Path Recommendation</Link>
            </div>



             
            
            
          
          </div>

       </main>
  )
}

export default page