'use client'

import React, { useState, useEffect } from 'react'
import { useAuth } from '../context/AuthContext'
import CareerResults from '../components/CareerResults'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

interface Question {
  id: number
  section: string
  question_number: number
  question_text: string
  option_a: string
  option_b: string
  option_c: string
  option_d: string
}

interface Section {
  id: string
  name: string
  question_count: number
}

const SECTION_INFO: { [key: string]: { title: string; icon: string; description: string } } = {
  APTITUDE: { title: 'Aptitude Test', icon: '🧠', description: 'Evaluate your logical and analytical abilities' },
  INTEREST: { title: 'Interest Assessment', icon: '💡', description: 'Discover what subjects and activities interest you' },
  PERSONALITY: { title: 'Personality Traits', icon: '👤', description: 'Understand your behavioral patterns and preferences' }
}

export default function RecomendationPage() {
  const { token } = useAuth()
  const [questions, setQuestions] = useState<{ [key: string]: Question[] }>({
    APTITUDE: [],
    INTEREST: [],
    PERSONALITY: []
  })
  const [sections, setSections] = useState<Section[]>([])
  const [loading, setLoading] = useState(true)
  const [currentSection, setCurrentSection] = useState(0)
  const [answers, setAnswers] = useState<{ [key: number]: string }>({})
  const [submitting, setSubmitting] = useState(false)
  const [results, setResults] = useState<any>(null)
  const [error, setError] = useState('')

  useEffect(() => {
    fetchQuestions()
  }, [])

  const fetchQuestions = async () => {
    try {
      const response = await fetch(`${API_URL}/api/career/questions/`)
      if (!response.ok) throw new Error('Failed to fetch questions')
      const data = await response.json()
      setQuestions(data.questions)
      setSections(data.sections)
      setLoading(false)
    } catch (err) {
      console.error('Error fetching questions:', err)
      setError('Failed to load questions. Please make sure the backend server is running.')
      setLoading(false)
    }
  }

  const handleAnswer = (questionId: number, option: string) => {
    setAnswers(prev => ({ ...prev, [questionId]: option }))
  }

  const handleNextSection = () => {
    if (currentSection < sections.length - 1) {
      setCurrentSection(currentSection + 1)
    }
  }

  const handlePrevSection = () => {
    if (currentSection > 0) {
      setCurrentSection(currentSection - 1)
    }
  }

  const getCurrentSectionKey = () => sections[currentSection]?.id || 'APTITUDE'

  const getCurrentQuestions = () => {
    const sectionKey = getCurrentSectionKey()
    return questions[sectionKey] || []
  }

  const isSectionComplete = () => {
    const currentQuestions = getCurrentQuestions()
    const answeredInSection = currentQuestions.filter(q => answers[q.id]).length
    return answeredInSection === currentQuestions.length
  }

  const getTotalAnswered = () => Object.keys(answers).length
  const getTotalQuestions = () => sections.reduce((acc, s) => acc + s.question_count, 0)

  const handleSubmit = async () => {
    if (getTotalAnswered() < getTotalQuestions()) {
      setError('Please answer all questions before submitting')
      return
    }

    setSubmitting(true)
    setError('')

    try {
      const responses = Object.entries(answers).map(([questionId, option]) => ({
        question_id: parseInt(questionId),
        option
      }))

      // Build headers with authentication if token is available
      const headers: { [key: string]: string } = { 'Content-Type': 'application/json' }
      if (token) {
        headers['Authorization'] = `Token ${token}`
      }

      const response = await fetch(`${API_URL}/api/career/submit/`, {
        method: 'POST',
        headers: headers,
        body: JSON.stringify({ responses })
      })

      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.error || 'Failed to submit assessment')
      }

      const data = await response.json()
      
      // Save session_id to localStorage for non-authenticated users
      if (data.session_id) {
        localStorage.setItem('career_session_id', data.session_id.toString())
      }
      
      setResults(data)
    } catch (err: any) {
      console.error('Error submitting:', err)
      setError(err.message || 'Failed to submit assessment. Please try again.')
    } finally {
      setSubmitting(false)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-indigo-50 to-purple-50">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-t-4 border-b-4 border-indigo-600 mx-auto mb-4"></div>
          <p className="text-gray-600 text-lg">Loading assessment...</p>
        </div>
      </div>
    )
  }

  if (results) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-indigo-50 to-purple-50 py-12">
        <CareerResults results={results} />
        <div className="text-center mt-8">
          <button
            onClick={() => { setResults(null); setAnswers({}); setCurrentSection(0); }}
            className="px-6 py-3 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition-colors"
          >
            Take Assessment Again
          </button>
        </div>
      </div>
    )
  }

  const currentQuestions = getCurrentQuestions()
  const sectionKey = getCurrentSectionKey()
  const sectionInfo = SECTION_INFO[sectionKey]

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 to-purple-50 py-8 px-4">
      <div >
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-2">
            Career Assessment
          </h1>
          <h3>Answer these questions to discover your ideal stream</h3>
        </div>

        {/* Progress Bar */}
        <div className="bg-white rounded-2xl p-4 mb-4 shadow-md" style={{marginBottom:"10px"}}>
          <div className="flex justify-between text-sm text-gray-600 mb-3">
            <span>Progress</span>
            <span>{getTotalAnswered()} / {getTotalQuestions()} answered</span>
          </div>
          <div className="h-3 bg-gray-200 rounded-full overflow-hidden">
            <div
              className="h-full bg-gradient-to-r from-indigo-500 to-purple-500 transition-all duration-300"
              style={{ width: `${(getTotalAnswered() / getTotalQuestions()) * 100}%` }}
            />
          </div>
        </div>

        {/* Section Tabs */}
        <div className="flex gap-3 mb-4 flex-wrap border-b p-4">
          {sections.map((section, index) => (
            <button
              key={section.id}
              onClick={() => setCurrentSection(index)}
              className={`px-4 py-2 rounded-lg font-medium transition-all ${
                index === currentSection
                  ? 'bg-indigo-600 text-white shadow-md'
                  : 'bg-white text-gray-600 hover:bg-gray-100'
              }`}
            >
              <span className="mr-2">{SECTION_INFO[section.id]?.icon}
              {section.name} </span>
            </button>
          ))}
        </div>

        {/* Error Message */}
        {error && (
          <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg mb-4">
            {error}
          </div>
        )}

        {/* Question Card */}
        <div className="bg-white rounded-2xl shadow-lg p-5">
          <div className='text-center border-b mb-4 pb-3'>
            <div className='mb-2'> <p className="text-4xl">{sectionInfo?.icon} <b>{sectionInfo?.title}</b> </p>
            </div>
           
            <div>
              <p className="text-gray-500">{sectionInfo?.description}</p>
            </div>
          </div>

          <div className="space-y-6 mt-5" style={{ display:"flex", justifyContent:"center",  flexDirection:"column"}}>
            {currentQuestions.map((question, index) => (
              <div key={question.id} className="bg-white rounded-2xl shadow-lg p-3">
                <p className="font-semibold text-gray-800 mb-4">
                  <span className="text-indigo-600 mr-2">Q{index + 1}.</span>
                  {question.question_text}
                </p>
                <div className="space-y-2 mb-4">
                  {['A', 'B', 'C', 'D'].map(option => {
                    
                    
                    const optionKey = `option_${option.toLowerCase()}` as keyof Question
                    const optionText = question[optionKey] as string
                    const isSelected = answers[question.id] === option
                    
                    
                    return (
                      <button
                        key={option}
                        onClick={() => handleAnswer(question.id, option)}
                        style={{
                          backgroundColor: isSelected ? '#2563eb' : '#f9fafb',
                          color: isSelected ? 'white' : '#374151',
                          border: isSelected ? '2px solid #1d4ed8' : '2px solid transparent',
                        }}
                        className={`w-full text-left p-3 rounded-lg transition-all ${
                          !isSelected && 'hover:bg-gray-100'
                        }`}
                      >
                        <span className="font-medium mr-2" style={{ color: isSelected ? 'white' : '#6b7280' }}>
                          {option}.
                        </span>
                        {optionText}
                      </button>
                    )
                  })}
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Navigation Buttons */}
        <div className="flex justify-between mt-5">
          <button
            onClick={handlePrevSection}
            disabled={currentSection === 0}
            className={`px-6 py-3 rounded-lg font-medium transition-colors ${
              currentSection === 0
                ? 'bg-gray-200 text-gray-400 cursor-not-allowed'
                : 'bg-gradient-to-r from-indigo-600 to-purple-600 text-white hover:from-indigo-700 hover:to-purple-700 shadow-lg'
            }`}
          >
            ← Previous
          </button>

          {currentSection === sections.length - 1 ? (
            <button
              onClick={handleSubmit}
              disabled={submitting || getTotalAnswered() < getTotalQuestions()}
              className={`px-8 py-3 rounded-lg font-medium transition-colors ${
                submitting || getTotalAnswered() < getTotalQuestions()
                  ? 'bg-gray-300 text-gray-500 cursor-not-allowed'
                  : 'bg-gradient-to-r from-indigo-600 to-purple-600 text-white hover:from-indigo-700 hover:to-purple-700 shadow-lg'
              }`}
            >
              {submitting ? 'Submitting...' : 'Get Results'}
            </button>
          ) : (
            <button
              onClick={handleNextSection}
              disabled={!isSectionComplete()}
              className={`px-6 py-3 rounded-lg font-medium transition-colors ${
                !isSectionComplete()
                  ? 'bg-gray-300 text-gray-500 cursor-not-allowed'
                  : 'bg-indigo-600 text-white hover:bg-indigo-700'
              }`}
            >
              Next →
            </button>
          )}
        </div>

        {/* Section Progress */}
        <div className="mt-6 text-center text-gray-500 text-sm">
          Section {currentSection + 1} of {sections.length}
        </div>
      </div>
    </div>
  )
}

