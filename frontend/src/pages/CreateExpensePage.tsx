import { useNavigate } from 'react-router-dom';
import { Snackbar, Alert } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import ExpenseForm from '../components/expenses/ExpenseForm';
import { useCreateExpense } from '../hooks/useExpenses';

export default function CreateExpensePage() {
  const navigate = useNavigate();
  const { mutate, loading, error, success } = useCreateExpense();

  const handleSubmit = async (data: any) => {
    await mutate(data);
  };

  return (
    <>
      <PageHeader title="Submit Expense Claim" />
      <ExpenseForm onSubmit={handleSubmit} loading={loading} error={error} />
      <Snackbar
        open={success}
        autoHideDuration={2000}
        onClose={() => navigate('/expenses')}
      >
        <Alert severity="success" variant="filled">
          Expense claim submitted successfully!
        </Alert>
      </Snackbar>
    </>
  );
}
