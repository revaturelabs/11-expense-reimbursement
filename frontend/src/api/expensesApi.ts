import axiosInstance from './axiosInstance';
import { ExpenseCreatePayload, ExpenseUpdatePayload, ExpenseListParams } from '../types/expense.types';

export const expensesApi = {
  create: async (payload: ExpenseCreatePayload) => {
    const response = await axiosInstance.post('/api/v1/expenses', payload);
    return response.data;
  },

  list: async (params: ExpenseListParams) => {
    const response = await axiosInstance.get('/api/v1/expenses', { params });
    return response.data;
  },

  getById: async (id: string) => {
    const response = await axiosInstance.get(`/api/v1/expenses/${id}`);
    return response.data;
  },

  update: async (id: string, payload: ExpenseUpdatePayload) => {
    const response = await axiosInstance.put(`/api/v1/expenses/${id}`, payload);
    return response.data;
  },
};
