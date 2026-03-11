export interface Expense {
  _id: string;
  expense_id: string;
  title: string;
  category: string;
  amount: number;
  currency: string;
  description: string;
  receipt_number: string | null;
  expense_date: string;
  status: string;
  created_by: string;
  created_by_name: string;
  version: number;
  created_at: string;
  updated_at: string;
}

export interface ExpenseCreatePayload {
  title: string;
  category: string;
  amount: number;
  currency?: string;
  description: string;
  receipt_number?: string;
  expense_date: string;
}

export interface ExpenseUpdatePayload {
  title?: string;
  category?: string;
  amount?: number;
  currency?: string;
  description?: string;
  receipt_number?: string;
  expense_date?: string;
  status?: string;
  version: number;
}

export interface ExpenseListParams {
  page?: number;
  limit?: number;
  status?: string;
  category?: string;
  date_from?: string;
  date_to?: string;
  search?: string;
}

export interface PaginatedResponse<T> {
  success: boolean;
  data: T[];
  pagination: {
    total: number;
    page: number;
    limit: number;
  };
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message: string;
}
