'use client'
import React from 'react'
import PredictionForm from '../components/PredictionForm'
import ResultsDisplay from '../components/ResultsDisplay'
import { useState , useMemo , useCallback} from 'react'
import { useAuth } from '../context/AuthContext'


export interface PredictionResult {
  college_name: string
  branch: string
  category: string
  location?: string
  nirf_ranking?: number
  prediction_confidence: number
  predicted_chance: string
  current_cutoff: number
  predicted_cutoff: number
  rank_difference: number
  exam_type: string
}

function page() {

     const { isAuthenticated, loading: authLoading } = useAuth()
      const [results, setResults] = useState<PredictionResult[]>([])
      const [loading, setLoading] = useState(false)
      const [displayCount, setDisplayCount] = useState(8) // Show 8 colleges at a time
    
      

     const handlePrediction = useCallback( async (formData: any) => {
    setLoading(true)
    setDisplayCount(8) // Reset to 8 when new search is made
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
      console.log(Response)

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
  }, [ setResults, setLoading, setDisplayCount])
  
  const handleShowMore = () => {
    setDisplayCount(prev => prev + 8) // Show 8 more colleges
  }
  
  // Get displayed results based on displayCount
  const displayedResults = results.slice(0, displayCount)
  const hasMore = results.length > displayCount
  
  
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
     
<main className="min-h-screen bg-gradient-to-br from-gray-100 to-gray-200  p-2  lg:px-8 md:px-8">
      <div className=" gap-8 items-start">
       {/* input panel */}
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-12">
            <h1 className="text-5xl font-bold  from-blue-600 via-purple-600 to-indigo-600 bg-clip-text text-transparent mb-4 animate-fade-in">
              College Predictor
            </h1>
            <p className="text-xl text-gray-600 max-w-2xl mx-auto animate-fade-in delay-200">
              Get accurate college predictions based on your JEE Mains and Advanced ranks using AI/ML technology
            </p>
          </div>

          <div className="w-full">
            <div className=" rounded-3xl md:p-8 shadow-lg shadow-blue-400 mb-5">
              <div className="form-card md:p-15 p-3">
                <PredictionForm onSubmit={handlePrediction} loading={loading} />
              </div>
            </div>

            <div className=" rounded-3xl md:p-8 shadow-lg shadow-blue-400 mt-5">
              
              <ResultsDisplay 
                results={displayedResults} 
                loading={loading} 
                totalResults={results.length}
                onShowMore={handleShowMore}
                hasMore={hasMore}
              />
              
            </div>
            </div>

        
        </div>
      </div>
    </main>
  )
}

export default page

