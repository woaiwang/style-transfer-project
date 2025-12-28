import axios from 'axios';

const API_URL = 'http://localhost:8000'; // Adjust the URL according to your backend configuration

export const uploadImage = async (formData) => {
    try {
        const response = await axios.post(`${API_URL}/upload`, formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
        });
        return response.data;
    } catch (error) {
        console.error('Error uploading image:', error);
        throw error;
    }
};

export const getResultImage = async (imageName) => {
    try {
        const response = await axios.get(`${API_URL}/output/${imageName}`, {
            responseType: 'blob',
        });
        return response.data;
    } catch (error) {
        console.error('Error fetching result image:', error);
        throw error;
    }
};