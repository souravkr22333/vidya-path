'use client';

import React, { useState, useEffect } from 'react';
import { useAuth } from '@/app/context/AuthContext';


interface ProfileData {
  first_name: string;
  last_name: string;
  phone: string;
  role: string;
  image?: string;
  username: string;
  email: string;
}

const ProfilePage = () => {
  const { user, token } = useAuth();
  const [profile, setProfile] = useState<ProfileData | null>(null);
  const [loading, setLoading] = useState(true);
  const [editing, setEditing] = useState(false);
  const [formData, setFormData] = useState({
    first_name: '',
    last_name: '',
    phone: '',
    role: ''
  });
  const [imageFile, setImageFile] = useState<File | null>(null);
  const [uploadProgress, setUploadProgress] = useState(0);
  const [error, setError] = useState('');

  useEffect(() => {
    if (user) fetchProfile();
  }, [user]);

  const fetchProfile = async () => {
    try {
      const response = await fetch('http://127.0.0.1:8000/api/auth/profile/', {
        headers: {
          'Authorization': `Token ${token}`,
        },
      });

      if (response.ok) {
        const data = await response.json();
        
        setProfile(data);
        
        setFormData({
          first_name: data.first_name || '',
          last_name: data.last_name || '',
          phone: data.phone || '',
          role: data.role || ''
        });
      }
    } catch (err) {
      console.error('Profile fetch error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleImageChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setImageFile(e.target.files[0]);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');

    const updateData = new FormData();
    updateData.append('first_name', formData.first_name);
    updateData.append('last_name', formData.last_name);
    updateData.append('phone', formData.phone);
    updateData.append('role', formData.role);
    if (imageFile) {
      updateData.append('image', imageFile);
    }

    try {
      const response = await fetch('http://127.0.0.1:8000/api/auth/profile/', {
        method: 'PUT',
        headers: {
          'Authorization': `Token ${token}`,
        },
        body: updateData,
      });

      if (response.ok) {
        const data = await response.json();
        setProfile(data);
        setEditing(false);
        alert('Profile updated successfully!');
      } else {
        const errorData = await response.json();
        setError(errorData.error || 'Update failed');
      }
    } catch (err) {
      setError('Network error. Please try again.');
    }
  };

  if (loading) {
    return <div className="min-h-screen flex items-center justify-center">Loading...</div>;
  }

  if (!user) {
    return <div className="min-h-screen flex items-center justify-center">Please log in</div>;
  }

  const roleDisplay = profile?.role === 'class_12' ? 'Class 12' : 'Counselling';

  return (
   
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4">
      <div className="max-w-2xl mx-auto">



        <div className="bg-white rounded-2xl shadow-xl overflow-hidden">
          <div className="p-8 border-b">
            <div className="flex items-center space-x-6">
              <div className="relative">
             
                  < div className="w-32 h-32 rounded-full border-4 border-white shadow-lg overflow-hidden">
                  <img 
src={profile?.image ? `http://127.0.0.1:8000/${profile.image}` : 'https://ui-avatars.com/api/?name=User&background=6B7280&color=fff&size=128&rounded=true&bold=true' } 
                    alt="Profile"
                    width={120}
                    height={120}
                    className="w-full h-full rounded-full object-cover bg-gray-200 flex items-center justify-center"
                    onError={(e) => {
e.currentTarget.src = 'https://ui-avatars.com/api/?name=User&background=6B7280&color=fff&size=128&rounded=true&bold=true';
                      e.currentTarget.className += ' bg-gray-200 flex items-center justify-center';
                    }}
                  />
                    </div>
               
                {editing && (
                  <label className="absolute -bottom-3 -right-3 bg-blue-500 p-3 rounded-full cursor-pointer hover:bg-blue-600 transition-all shadow-lg border-4 border-white">
                    <svg className="w-5 h-5 text-white" fill="currentColor" viewBox="0 0 20 20">
                      <path d="M13.586 3.586a2 2 0 112.828 2.828l-.793.793-2.828-2.828.793-.793zM11.379 5.793L3 14.172V17h2.828l8.38-8.379-2.83-2.828z" />
                    </svg>
                    <input
                      type="file"
                      accept="image/*"
                      onChange={handleImageChange}
                      className="hidden"
                    />
                  </label>
                )}
              </div>
              <div  style={{margin:"10px"}}>
                <h2 className="text-3xl font-bold text-gray-900 ">
                  Welcome &nbsp;&nbsp;
                  {profile?.first_name || profile?.username || 'User'}
                  {profile?.last_name && ` ${profile.last_name}`}
                </h2>
              
              </div>
               <div>  <button
                  onClick={() => setEditing(true)}
                  className="w-full px-6 py-3 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg hover:from-indigo-600 hover:to-purple-700 transition-all shadow-lg hover:shadow-xl font-medium"
                >
                  Edit Profile
                </button>
                </div>
            </div>
          </div>

          <div className="p-8">
            {editing ? (
              <form onSubmit={handleSubmit} className="space-y-6">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Role
                  </label>
                  <select
                    value={formData.role}
                    onChange={(e) => setFormData({...formData, role: e.target.value})}
                    className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                    disabled
                  >
                    <option value="class_12">Class 12 (Path Recommendation)</option>
                    <option value="counselling">Counselling (College Prediction)</option>
                  </select>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      First Name
                    </label>
                    <input
                      type="text"
                      value={formData.first_name}
                      onChange={(e) => setFormData({...formData, first_name: e.target.value})}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Last Name
                    </label>
                    <input
                      type="text"
                      value={formData.last_name}
                      onChange={(e) => setFormData({...formData, last_name: e.target.value})}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                    />
                  </div>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Phone Number
                  </label>
                  <input
                    type="tel"
                    value={formData.phone}
                    onChange={(e) => setFormData({...formData, phone: e.target.value})}
                    className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                  />
                </div>

                <div className="flex space-x-4 pt-4">
                  <button
                    type="button"
                    onClick={() => setEditing(false)}
                    className="flex-1 px-6 py-3 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors"
                  >
                    Cancel
                  </button>
                  <button
                    type="submit"
                    className="flex-1 px-6 py-3 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg hover:from-indigo-600 hover:to-purple-700 transition-all shadow-lg hover:shadow-xl"
                  >
                    Save Changes
                  </button>
                </div>
              </form>
            ) : (
              <div className="space-y-6">
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Role
                    </label>
                    <p className="p-3 bg-gray-50 rounded-lg text-lg font-medium">
                      {roleDisplay}
                    </p>
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Username
                    </label>
                    <p className="p-3 bg-gray-50 rounded-lg">
                      @{profile?.username}
                    </p>
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Email
                    </label>
                    <p className="p-3 bg-gray-50 rounded-lg">
                      {profile?.email}
                    </p>
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Phone
                    </label>
                    <p className="p-3 bg-gray-50 rounded-lg">
                      {profile?.phone || 'Not set'}
                    </p>
                  </div>
                </div>

              
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default ProfilePage;

