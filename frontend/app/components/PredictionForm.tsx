'use client'

import { useState } from 'react'

interface PredictionFormProps {
  onSubmit: (data: any) => void
  loading: boolean
  
  
}

const BRANCH_OPTIONS = [
  { value: 'CSE', label: 'Computer Science Engineering' },
  { value: 'ECE', label: 'Electronics and Communication' },
  { value: 'ME', label: 'Mechanical Engineering' },
  { value: 'EE', label: 'Electrical Engineering' },
  { value: 'CE', label: 'Civil Engineering' },
  { value: 'CHE', label: 'Chemical Engineering' },
  { value: 'AERO', label: 'Aerospace Engineering' },
  { value: 'BIOTECH', label: 'Biotechnology' },
  { value: 'CHEM', label: 'Chemical Engineering' },
  { value: 'MINING', label: 'Mining Engineering' },
  { value: 'METALLURGY', label: 'Metallurgical Engineering' },
  { value: 'EARTHQUAKE', label: 'Earthquake Engineering' },
  { value: 'MATERIALS', label: 'Materials Science' },
  { value: 'PHARMA', label: 'Pharmaceutical Engineering' },
  { value: 'BIOMED', label: 'Biomedical Engineering' },
  { value: 'IT', label: 'Information Technology' },
  { value: 'ELECTRONICS', label: 'Electronics and Communication' },
]

const COLLEGE_TYPE_OPTIONS = [
  { value: 'IIT', label: 'IIT' },
  { value: 'NIT', label: 'NIT' },
  { value: 'IIIT', label: 'IIIT' },
  { value: 'GFTI', label: 'GFTI' },
  { value: 'STATE', label: 'State IIT' },
  { value: 'PRIVATE', label: 'Private' },
]

const CATEGORY_OPTIONS = [
  { value: 'GEN', label: 'General' },
  { value: 'OBC', label: 'OBC' },
  { value: 'SC', label: 'SC' },
  { value: 'ST', label: 'ST' },
  { value: 'EWS', label: 'EWS' },
]

export default function PredictionForm({ onSubmit, loading  }: PredictionFormProps) {
  const [formData, setFormData] = useState({
    jee_mains_rank: '',
    jee_advanced_rank: '',
    category: 'GEN',
    preferred_branches: [] as string[],
    preferred_college_types: [] as string[],
  })

  

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()

    const submitData = {
      ...formData,
      jee_mains_rank: formData.jee_mains_rank ? parseInt(formData.jee_mains_rank) : undefined,
      jee_advanced_rank: formData.jee_advanced_rank ? parseInt(formData.jee_advanced_rank) : undefined,
      preferred_branches: formData.preferred_branches,
      preferred_college_types: formData.preferred_college_types,
    }

    onSubmit(submitData)
  }

  const handleBranchChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const selectedBranches = Array.from(e.target.selectedOptions, option => option.value)
    setFormData(prev => ({
      ...prev,
      preferred_branches: selectedBranches
    }))
  }

  const handleCollegeTypeChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const selectedTypes = Array.from(e.target.selectedOptions, option => option.value)
    setFormData(prev => ({
      ...prev,
      preferred_college_types: selectedTypes
    }))
  }

  return (
    <form onSubmit={handleSubmit} >
      <div className="text-center">
        <h2 className="text-3xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text mb-1">
          Get Your College Predictions
        </h2>
        <p className="text-gray-600 mb-8">
          Enter your details to discover your best college matches
        </p>
      </div>

      {/* JEE Mains Rank */}
      <div className='mb-2'>
        <label className="block text-xs font-bold text-slate-400 tracking-widest mb-1 ">
          JEE Mains Rank (Optional)
        </label>
        <input
          type="number"
          value={formData.jee_mains_rank}
          onChange={(e) => setFormData(prev => ({ ...prev, jee_mains_rank: e.target.value }))}
          className=" input-modern w-full"
          placeholder="Enter your JEE Mains rank"
        />
      </div>

      {/* JEE Advanced Rank */}
      <div className='mb-2'>
        <label className=" block text-xs font-bold text-slate-400 tracking-widest mb-1">
          JEE Advanced Rank (Optional)
        </label>
        <input
          type="number"
          value={formData.jee_advanced_rank}
          onChange={(e) => setFormData(prev => ({ ...prev, jee_advanced_rank: e.target.value }))}
          className="input-modern"
          placeholder="Enter your JEE Advanced rank"
        />
        <p className="text-sm text-gray-500 mt-1">
          Provide at least one rank (Mains or Advanced)
        </p>
      </div>

      {/* Category */}

      <div className='mb-2' >
        <label className="block text-xs font-bold text-slate-400 tracking-widest mb-1">
          Category
        </label>
        <select
          value={formData.category}
          onChange={(e) => setFormData(prev => ({ ...prev, category: e.target.value }))}
          className="input-modern" style={{marginRight:"5px"}}
        >
          {CATEGORY_OPTIONS.map(option => (
            <option key={option.value} value={option.value}>
              {option.label}
            </option>
          ))}
        </select>
      </div>
           <div className='md:grid md:grid-cols-2 md:gap-3'>
      {/* Preferred Branches */}
      <div className='mb-2'>
        <label className="block text-xs font-bold text-slate-400 tracking-widest mb-1 " style={{marginLeft:"5px"}}>
          Preferred Branches (Select all that apply) 
        </label>
        <select
          multiple
          value={formData.preferred_branches}
          onChange={handleBranchChange}
          className="input-modern w-full " style={{marginRight:"10px"}}
        >

          {BRANCH_OPTIONS.map(branch => (

            <option key={branch.value} value={branch.value}>
              {branch.label}
            </option>
          ))}
        </select>
       
      </div>

      

      {/* Preferred College Types */}
      <div className='mb-2'>
        <label className="block text-xs font-bold text-slate-400 tracking-widest mb-1 md:ml-1">
          College Types (Select all that apply)
        </label>
        <select
          multiple
          value={formData.preferred_college_types}
          onChange={handleCollegeTypeChange}
          className="input-modern w-full md:ml-1" 
        >
          {COLLEGE_TYPE_OPTIONS.map(type => (
            <option key={type.value} value={type.value}>
              {type.label}
            </option>
          ))}
        </select>
       
      </div>
      </div>
       <p className="text-sm text-gray-500 mt-2">
          Hold Ctrl (Cmd on Mac) to select multiple types. Leave empty to consider all college types.
        </p>

      {/* Submit Button */}
      <div className="flex justify-center">
      <button 
        type="submit"
        disabled={loading || (!formData.jee_mains_rank && !formData.jee_advanced_rank)}
        className="btn-primary hover-lift mt-4"
      >
        {loading ? 'Predicting...' : 'Predict Colleges'}
      </button>
      </div>
    </form>
  )
}
