import { PredictionResult } from '../dashboard/page'
import { TrendingUp, TrendingDown, Minus, Sparkles, Dot } from 'lucide-react'

interface ResultsDisplayProps {
  results: PredictionResult[]
  loading: boolean
  totalResults?: number
  onShowMore?: () => void
  hasMore?: boolean
}






const getChanceColor = (chance: string) => {
  switch (chance.toLowerCase()) {
    case 'very high':
      return 'text-green-700 border-green-200'
    case 'high':
      return 'text-green-400  border-green-200'
    case 'medium':
      return 'text-yellow-600 border-yellow-200'
    case 'low':
      return 'text-gray-400  border-gray-200'
    case 'very low':
      return 'text-red-700  border-red-200'
    case 'extremely low':
      return 'text-red-900  border-red-200'
    default:
      return 'text-gray-600  border-gray-200'
  }
}

const getCardColor = (chance: string) => {
  switch (chance.toLowerCase()) {
    case 'very high':
      return  '   border-green-400 bg-green-40/30' // Light green background for very high chance
    case 'high':
      return ' border-green-500 bg-green-50/30 '
    case 'medium':
      return ' border-yellow-400 bg-yellow-50/30'
    case 'low':
      return ' border-red-200 bg-red-30/30'
    case 'very low':
      return ' border-red-400 bg-red-40/30'
    case 'extremely low':
      return '  border-red-800 bg-red-50/30'
    default:
      return ' border-blue-400 bg-blue-50/30'
  }
}

const getChanceIcon = (chance: string) => {
  switch (chance.toLowerCase()) {
    case 'very high':
      return <Sparkles className="w-4 h-4 " /> 
    case 'high':
      return <TrendingUp className="w-4 h-4" />
    case 'medium':
      return <Minus className="w-4 h-4" />
    case 'low':
    case 'very low':
    case 'extremely low':
      return <TrendingDown className="w-4 h-4" />
    default:
      return <Dot className="w-4 h-4" />
  }
}

const getRankDifferenceColor = (difference: number) => {
  if (difference > 0) {
    return 'text-red-600'
  } else if (difference < 0) {
    return 'text-green-600'
  }
  return 'text-gray-600'
}


export default function ResultsDisplay({ results, loading, totalResults, onShowMore, hasMore }: ResultsDisplayProps) {
  if (loading) {
    return (
      <div className="bg-white rounded-2xl shadow-lg p-8">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="text-gray-600 mt-4">Analyzing data and predicting colleges...</p>
        </div>
      </div>
    )
  }

  if (results.length === 0) {
    return (
      <div className="bg-white rounded-2xl shadow-lg p-8 text-center ">
        <div className="w-24 h-24 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
          <span className="text-2xl">🎓</span>
        </div>
        <h3 className="text-xl font-semibold text-gray-900 mb-2">No Predictions Yet</h3>
        <p className="text-gray-600">
          Enter your JEE rank and preferences to see college predictions
        </p>
      </div>
    )
  }

  return (
    <div className="results-card  bg-black-500/10 rounded-2xl p-6 shadow-lg bg-gray-400">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
          College Prediction Results
        </h2>
        <span className="text-gray-600">
         <b> {results.length} &nbsp;  colleges found </b>
        </span>
      </div>

      <div className="space-y-6 ">
        {(() => {
          // Group results by category-branch combination
          const groupedResults = results.reduce((groups, result) => {
            const key = `${result.category}-${result.branch}`;
            if (!groups[key]) {
              groups[key] = {
                category: result.category,
                branch: result.branch,
                colleges: []
              };
            }
            groups[key].colleges.push(result);
            return groups;
          }, {} as Record<string, { category: string; branch: string; colleges: typeof results }>);

          return Object.values(groupedResults).map((group, groupIndex) => (
            <div key={`${group.category}-${group.branch}-${groupIndex}`} className="group-section" style={{marginTop:"10px"}}>
              <div className="flex items-center mb-4">
                <h3 className="text-xl font-bold text-gray-900">
                  {group.category} - {group.branch} &nbsp;&nbsp;
                </h3>
                <span className="ml-2 text-sm text-gray-500 bg-gray-100 px-2 py-1 rounded-full">
                  {group.colleges.length} colleges
                </span>
              </div>

              <div className="space-y-3">
                {group.colleges.map((result, index) => (
                  <div
                    key={`${result.college_name}-${result.branch}-${index}`}
                    className= {`glass-card rounded-2xl p-6 border-l-4 border ${getCardColor(result.predicted_chance)} hover:shadow-lg transition-all group relative overflow-hidden`}
                    
                  >
                    <div className="flex items-start justify-between mb-3">
                      <div>
                        <h4 className="text-lg font-semibold text-gray-900">
                          {result.college_name}
                        </h4>
                        <div className="text-gray-600 mt-2">
                          Location: {result.location}
                        </div>
                        <div className="flex items-center gap-4 text-sm text-gray-500 mt-1">
                          {result.nirf_ranking && <span>NIRF: {result.nirf_ranking}</span>}
                        </div>
                        <div className="text-sm text-gray-500 mt-1">
                          Branch : {result.branch}
                        </div>
                      </div>

                      <div className={`flex items-center space-x-1 px-3 py-1 rounded-full border ${getChanceColor(result.predicted_chance)}`}>
                        {getChanceIcon(result.predicted_chance)}
                        <span className="text-sm font-medium">{result.predicted_chance} Chance</span>
                      </div>
                    </div>

                    <div className="grid grid-cols-2 gap-4 text-sm mb-3">
                      <div>
                        <span className="text-gray-500">Current Cutoff:</span>
                        <span className="font-medium ml-2">{result.current_cutoff}</span>
                      </div>
                     
                      <div>
                        <span className="text-gray-500">Prediction Confidence:</span>
                        <span className="font-medium ml-2">
                          {result.prediction_confidence }
                        </span>
                      </div>
                    </div>

                    {result.rank_difference !== undefined && (
                      <div className="text-sm mb-3">
                        <span className="text-gray-500">Rank Difference:</span>
                        <span className={`font-medium ml-2 ${getRankDifferenceColor(result.rank_difference)}`}>
                          {result.rank_difference > 0 ? '+' : ''}{result.rank_difference.toLocaleString()}
                          ({result.rank_difference < 0 ? 'Better than cutoff' :
                            result.rank_difference < 1000 ? 'Close to cutoff' : 'Far from cutoff'})
                        </span>
                      </div>
                    )}

                    {result.exam_type && (
                      <div className="text-sm mb-3">
                        <span className="text-gray-500">Based on:</span>
                        <span className="font-medium ml-2">{result.exam_type} Exam</span>
                      </div>
                    )}

                    {/* Confidence Bar */}
                    {/* <div className="mt-3">
                      <div className="w-full bg-gray-200 rounded-full h-2">
              
                        <div
                          className="h-2 rounded-full bg-blue-600 transition-all duration-500"
                          style={{ width: `${result.prediction_confidence * 100}%` }}
                        ></div>
                      </div>
                    </div> */}
                  </div>
                ))}
              </div>
            </div>
          ));
        })()}
      </div>

      {/* Show More Button */}
      {hasMore && onShowMore && (
        <div className="mt-6 text-center">
          <button
            onClick={onShowMore}
            className="px-6 py-3 bg-blue-600 text-white rounded-lg font-semibold hover:bg-blue-700 transition-colors"
          >
            Show More Colleges
          </button>
          <p className="text-gray-500 mt-2 text-sm">
            Showing {results.length} of {totalResults} colleges
          </p>
        </div>
      )}

      <div className="  bg-gradient-to-r from-blue-50 to-indigo-50 mt-5 m-auto " style={{padding:"15px",backgroundColor:"red",borderRadius:"10px",border:"2px solid grey", width:"50%",alignContent:"center"}}>
        <h4 className="font-semibold text-blue-900 mb-2 text-center ">Disclaimer</h4>
        <p className="text-blue-800 text-sm">
          Predictions are based on historical cutoff data and AI/ML algorithms.
          Actual admissions may vary based on multiple factors including seat availability,
          reservation policies, and current year competition.
        </p>
      </div>
    </div>
  )
}
