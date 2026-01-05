import axios from 'axios';

const API_URL = 'http://127.0.0.1:8000/api/';

interface OrderItem {
  id: string;
  name: string;
  price: number;
  quantity: number;
  image: string;
}

interface CustomerInfo {
  firstName: string;
  lastName: string;
  email: string;
  phone: string;
  address: string;
  city: string;
  state: string;
  zipCode: string;
  country: string;
}

interface PaymentInfo {
  method: string;
  cardNumber?: string;
  cardName?: string;
  expiryDate?: string;
  cvv?: string;
}

interface OrderData {
  items: OrderItem[];
  customerInfo: CustomerInfo;
  paymentInfo: PaymentInfo;
  notes: string;
  subtotal: number;
  shipping: number;
  total: number;
}

export const placeOrder = async (orderData: any) => {
  const token = localStorage.getItem('token');
  if (!token) {
    throw new Error('You need to be logged in to place an order.');
  }

  const response = await axios.post(`${API_URL}orders/`, orderData, {
    headers: {
      'Authorization': `Token ${token}`,
    },
  });

  return response.data;
}; 