import axios from 'axios';

const API_URL = 'http://127.0.0.1:8000/api/';

const api = axios.create({
    baseURL: API_URL,
});

// Function to get all products
export const getProducts = () => {
    return api.get('products/');
};

// Function to get all categories
export const getCategories = () => {
    return api.get('categories/');
};

// Function for user registration
export const signup = (userData: any) => {
    return api.post('register/', userData);
};

// Function for user login
export const login = (credentials: any) => {
    return api.post('login/', credentials);
};

// Neo4j-powered recommendation functions
export const getRecommendations = (token: string) => {
    return api.get('recommendations/', {
        headers: {
            'Authorization': `Token ${token}`,
        },
    });
};

export const getPopularProducts = () => {
    return api.get('popular/');
};

export const getMyPurchases = (token: string) => {
    return api.get('my-purchases/', {
        headers: {
            'Authorization': `Token ${token}`,
        },
    });
};

// You can add more functions here for creating, updating, deleting, etc. 