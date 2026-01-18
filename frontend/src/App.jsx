import { useState } from 'react'

function App() {
  const [formData, setFormData] = useState({
    N: 90,
    P: 42,
    K: 43,
    Temperature: 20,
    Humidity: 82,
    pH: 6.5,
    Rainfall: 200
  })

  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: parseFloat(e.target.value)
    })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError(null)
    setResult(null)

    try {
      const response = await fetch('http://localhost:5000/api/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      })

      if (!response.ok) {
        throw new Error('Failed to fetch prediction')
      }

      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  // Sustainability Tips Database (Frontend Copy or could be moved to Backend)
  const getSustainabilityTip = (crop) => {
    const tips = {
      rice: "Use Alternate Wetting and Drying (AWD) to save water.",
      maize: "Rotate with legumes to fix nitrogen in soil.",
      chickpea: "Inputs minimal fertilizer; good for soil health.",
      // ... (Add more or keep simple for demo)
      default: "Ensure organic matter is added to the soil regularly."
    }
    return tips[crop.toLowerCase()] || tips['default']
  }

  return (
    <div className="min-h-screen p-8 font-sans">
      <div className="max-w-4xl mx-auto">
        <header className="text-center mb-10">
          <h1 className="text-5xl font-bold text-nature-800 mb-2">AgroSmart 🌱</h1>
          <p className="text-nature-600 text-xl">AI-Powered Sustainable Crop Recommendation</p>
        </header>

        <div className="grid md:grid-cols-2 gap-8">
          {/* Input Form */}
          <div className="bg-white p-6 rounded-2xl shadow-xl border border-nature-100">
            <h2 className="text-2xl font-semibold mb-6 text-nature-700 border-b pb-2">Soil & Weather Data</h2>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700">Nitrogen (N)</label>
                  <input type="number" name="N" value={formData.N} onChange={handleChange} className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-nature-500 focus:ring-nature-500 p-2 bg-nature-50" />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700">Phosphorus (P)</label>
                  <input type="number" name="P" value={formData.P} onChange={handleChange} className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-nature-500 focus:ring-nature-500 p-2 bg-nature-50" />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700">Potassium (K)</label>
                  <input type="number" name="K" value={formData.K} onChange={handleChange} className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-nature-500 focus:ring-nature-500 p-2 bg-nature-50" />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700">pH Level</label>
                  <input type="number" step="0.1" name="pH" value={formData.pH} onChange={handleChange} className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-nature-500 focus:ring-nature-500 p-2 bg-nature-50" />
                </div>
              </div>

              <div className="grid grid-cols-3 gap-2">
                <div>
                  <label className="block text-sm font-medium text-gray-700">Temp (°C)</label>
                  <input type="number" name="Temperature" value={formData.Temperature} onChange={handleChange} className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-nature-500 focus:ring-nature-500 p-2 bg-nature-50" />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700">Humidity (%)</label>
                  <input type="number" name="Humidity" value={formData.Humidity} onChange={handleChange} className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-nature-500 focus:ring-nature-500 p-2 bg-nature-50" />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700">Rain (mm)</label>
                  <input type="number" name="Rainfall" value={formData.Rainfall} onChange={handleChange} className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-nature-500 focus:ring-nature-500 p-2 bg-nature-50" />
                </div>
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full bg-nature-600 text-white py-3 px-4 rounded-xl font-bold hover:bg-nature-700 transition duration-300 transform hover:scale-[1.02] shadow-lg disabled:opacity-50"
              >
                {loading ? 'Analyzing Soil...' : '🌱 Recommend Crop'}
              </button>
            </form>
          </div>

          {/* Results Area */}
          <div className="space-y-6">
            <div className="bg-white p-6 rounded-2xl shadow-xl border border-nature-100 min-h-[200px] flex flex-col justify-center items-center text-center">
              {!result && !loading && !error && (
                <div className="text-gray-400">
                  <p className="text-6xl mb-4">🌾</p>
                  <p>Enter details to see the best crop.</p>
                </div>
              )}

              {loading && (
                <div className="animate-pulse flex flex-col items-center">
                  <div className="h-12 w-12 border-4 border-nature-500 border-t-transparent rounded-full animate-spin mb-4"></div>
                  <p className="text-nature-600 font-medium">Consulting AI Model...</p>
                </div>
              )}

              {error && (
                <div className="text-red-500">
                  <p className="font-bold">Error:</p>
                  <p>{error}</p>
                </div>
              )}

              {result && (
                <div className="w-full animate-fade-in-up">
                  <p className="text-sm text-gray-500 uppercase tracking-wide font-semibold">Recommended Crop</p>
                  <h3 className="text-5xl font-extrabold text-nature-800 my-4 capitalize">{result.crop}</h3>
                  <div className="inline-block bg-nature-100 text-nature-800 px-3 py-1 rounded-full text-sm font-medium mb-6">
                    Confidence: {(result.confidence * 100).toFixed(1)}%
                  </div>

                  <div className="bg-nature-50 p-4 rounded-xl border border-nature-200 text-left">
                    <h4 className="flex items-center text-nature-800 font-bold mb-2">
                      <span className="text-xl mr-2">🌍</span> Sustainability Insight
                    </h4>
                    <p className="text-nature-700 text-sm leading-relaxed">
                      {getSustainabilityTip(result.crop)}
                    </p>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
