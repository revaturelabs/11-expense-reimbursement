import { useParams } from 'react-router-dom';
import PageHeader from '../components/layout/PageHeader';
import ExpenseDetail from '../components/expenses/ExpenseDetail';
import { useExpenseDetail } from '../hooks/useExpenses';

export default function ExpenseDetailPage() {
  const { id } = useParams<{ id: string }>();
  const { data, loading, error } = useExpenseDetail(id);

  return (
    <>
      <PageHeader title="Expense Details" />
      <ExpenseDetail data={data} loading={loading} error={error} />
    </>
  );
}
