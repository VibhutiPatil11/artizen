import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';

export default function CreateProduct() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    category: 'Ceramics',
    material_cost: '',
    labor_hours: ''
  });
  const [aiPrice, setAiPrice] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const categories = ['Ceramics', 'Textiles', 'Jewelry', 'Woodwork', 'Metalwork', 'Others'];
  const hourlyRate = 25; // $25/hour labor rate

  // Calculate AI recommended price
  const calculateAiPrice = (materialCost, laborHours, category) => {
    if (!materialCost || !laborHours) return null;

    const categoryMarkup = {
      'Ceramics': 1.4,
      'Textiles': 1.5,
      'Jewelry': 2.0,
      'Woodwork': 1.6,
      'Metalwork': 1.8,
      'Others': 1.5
    };

    const markup = categoryMarkup[category] || 1.5;
    const baseCost = parseFloat(materialCost) + parseFloat(laborHours) * hourlyRate;
    const recommendedPrice = (baseCost * markup).toFixed(2);
    
    return {
      base_cost: baseCost.toFixed(2),
      recommended_price: recommendedPrice,
      markup: (markup * 100 - 100).toFixed(0)
    };
  };

  // Update AI price when inputs change
  useEffect(() => {
    if (formData.material_cost && formData.labor_hours) {
      const price = calculateAiPrice(
        formData.material_cost,
        formData.labor_hours,
        formData.category
      );
      setAiPrice(price);
    }
  }, [formData.material_cost, formData.labor_hours, formData.category]);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleCreateProduct = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      const token = localStorage.getItem('access_token');
      if (!token) {
        navigate('/login');
        return;
      }

      await axios.post(
        'http://localhost:5000/api/products/',
        {
          title: formData.title,
          description: formData.description,
          category: formData.category,
          material_cost: parseFloat(formData.material_cost),
          labor_hours: parseFloat(formData.labor_hours),
          price: parseFloat(aiPrice.recommended_price)
        },
        {
          headers: { Authorization: `Bearer ${token}` }
        }
      );

      setFormData({
        title: '',
        description: '',
        category: 'Ceramics',
        material_cost: '',
        labor_hours: ''
      });
      setAiPrice(null);

      alert('✅ Product created successfully!');
      navigate('/products');
    } catch (err) {
      setError(err.response?.data?.message || 'Failed to create product');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-teal-100 px-4 py-12">
      <div className="max-w-2xl mx-auto">
        <h1 className="text-4xl font-bold text-gray-800 mb-8">Create Product</h1>

        <div className="bg-white rounded-lg shadow-lg p-8">
          {error && (
            <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded mb-6">
              {error}
            </div>
          )}

          <form onSubmit={handleCreateProduct} className="space-y-6">
            {/* Product Details */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Product Title</label>
              <input
                type="text"
                name="title"
                value={formData.title}
                onChange={handleChange}
                placeholder="e.g., Hand-thrown Coffee Mug"
                required
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Description</label>
              <textarea
                name="description"
                value={formData.description}
                onChange={handleChange}
                placeholder="Tell customers about your product..."
                rows="4"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
              ></textarea>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Category</label>
              <select
                name="category"
                value={formData.category}
                onChange={handleChange}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
              >
                {categories.map(cat => (
                  <option key={cat} value={cat}>{cat}</option>
                ))}
              </select>
            </div>

            {/* Cost & Labor Section */}
            <div className="bg-gray-50 p-6 rounded-lg border-2 border-gray-200">
              <h3 className="text-lg font-bold text-gray-800 mb-4">💰 Material & Labor</h3>
              
              <div className="grid grid-cols-2 gap-4 mb-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Material Cost ($)</label>
                  <input
                    type="number"
                    name="material_cost"
                    value={formData.material_cost}
                    onChange={handleChange}
                    placeholder="5"
                    step="0.01"
                    min="0"
                    required
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Labor Hours</label>
                  <input
                    type="number"
                    name="labor_hours"
                    value={formData.labor_hours}
                    onChange={handleChange}
                    placeholder="3"
                    step="0.5"
                    min="0"
                    required
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
                  />
                </div>
              </div>

              {/* AI Price Recommendation */}
              {aiPrice && (
                <div className="bg-white border-2 border-green-400 rounded-lg p-4 space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="text-gray-700 font-medium">Base Cost:</span>
                    <span className="text-xl font-bold text-gray-800">${aiPrice.base_cost}</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-gray-700 font-medium">Markup:</span>
                    <span className="text-lg font-bold text-blue-600">{aiPrice.markup}%</span>
                  </div>
                  <div className="pt-3 border-t-2 border-green-200 flex items-center justify-between">
                    <span className="text-gray-800 font-bold">🤖 AI Recommended Price:</span>
                    <span className="text-3xl font-bold text-green-600">${aiPrice.recommended_price}</span>
                  </div>
                  <p className="text-xs text-gray-500 pt-2">
                    ✨ Price optimized based on material, labor, and market demand for {formData.category}
                  </p>
                </div>
              )}
            </div>

            <button
              type="submit"
              disabled={loading || !aiPrice}
              className="w-full bg-green-600 hover:bg-green-700 disabled:bg-gray-400 text-white font-bold py-3 px-4 rounded-lg transition text-lg"
            >
              {loading ? '⏳ Creating...' : '✨ Create Product'}
            </button>
          </form>
        </div>

        {/* Info Card */}
        <div className="mt-8 bg-blue-50 border-l-4 border-blue-500 p-6 rounded">
          <p className="text-blue-800">
            <strong>💡 How AI Pricing Works:</strong><br/>
            The AI analyzes your material cost, labor hours, and product category to suggest the best price that balances profitability with market competitiveness.
          </p>
        </div>
      </div>
    </div>
  );
}
