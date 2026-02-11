'use client'
import React from 'react'
import PredictionForm from '../components/PredictionForm'
import ResultsDisplay from '../components/ResultsDisplay'
import { useState } from 'react'
import { useAuth } from '../context/AuthContext'


export interface PredictionResult {
  college_name: string
  branch: string
  category: string
  location?: string
  nirf_ranking?: number
  prediction_confidence: number
  predicted_chance: string
  current_cutoff?: number
  predicted_cutoff?: number
  rank_difference?: number
  exam_type?: string
}

function page() {

     const { isAuthenticated, loading: authLoading } = useAuth()
      const [results, setResults] = useState<PredictionResult[]>([])
      const [loading, setLoading] = useState(false)
    

     const handlePrediction = async (formData: any) => {
    setLoading(true)
    try {
      const token = localStorage.getItem('authToken')
      const response = await fetch('http://localhost:8000/api/predict/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          ...(token && { 'Authorization': `Token ${token}` }),
        },
        body: JSON.stringify(formData),
      })

      if (response.ok) {
        const data = await response.json()
        setResults(data)
        console.log('Prediction results:', data)
      } else {
        console.error('Prediction failed')
      }
    } catch (error) {
      console.error('Error:', error)
    } finally {
      setLoading(false)
    }
  }
  
  
  if (authLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-600"></div>
          <p className="mt-4 text-gray-600">Loading...</p>
        </div>
      </div>
    )
  }


  return (
     
<main className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-100">
      <div className="container mx-auto px-4 py-8">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-12">
            <h1 className="text-5xl font-bold  from-blue-600 via-purple-600 to-indigo-600 bg-clip-text text-transparent mb-4 animate-fade-in">
              College Predictor
            </h1>
            <p className="text-xl text-gray-600 max-w-2xl mx-auto animate-fade-in delay-200">
              Get accurate college predictions based on your JEE Mains and Advanced ranks using AI/ML technology
            </p>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <div className="lg:col-span-1">
              <div className="form-card animate-fade-in delay-300">
                <PredictionForm onSubmit={handlePrediction} loading={loading} />
              </div>
            </div>

            <div className="lg:col-span-2">
              <ResultsDisplay results={results} loading={loading} />
            </div>
          </div>
        </div>
      </div>
    </main>
  )
}

export default page

