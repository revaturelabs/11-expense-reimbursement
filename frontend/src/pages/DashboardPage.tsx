import { Typography, Grid, Card, CardContent } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import { useExpenseList } from '../hooks/useExpenses';
import { formatCurrency } from '../utils/formatters';

export default function DashboardPage() {
  const { data, total, loading } = useExpenseList({ page: 1, limit: 100 });

  const pendingCount = data.filter((e) => e.status === 'pending').length;
  const approvedCount = data.filter((e) => e.status === 'approved').length;
  const paidCount = data.filter((e) => e.status === 'paid').length;
  const rejectedCount = data.filter((e) => e.status === 'rejected').length;
  const totalAmount = data.reduce((sum, e) => sum + e.amount, 0);

  const stats = [
    { label: 'Total Claims', value: total, color: '#2e7d32' },
    { label: 'Pending', value: pendingCount, color: '#ed6c02' },
    { label: 'Approved', value: approvedCount, color: '#0288d1' },
    { label: 'Paid', value: paidCount, color: '#2e7d32' },
    { label: 'Rejected', value: rejectedCount, color: '#d32f2f' },
  ];

  return (
    <>
      <PageHeader title="Dashboard" />
      <Grid container spacing={3}>
        {stats.map((stat) => (
          <Grid item xs={12} sm={6} md={3} key={stat.label}>
            <Card>
              <CardContent>
                <Typography variant="subtitle2" color="text.secondary">
                  {stat.label}
                </Typography>
                <Typography variant="h4" sx={{ color: stat.color, mt: 1 }}>
                  {loading ? '...' : stat.value}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Typography variant="subtitle2" color="text.secondary">
                Total Amount
              </Typography>
              <Typography variant="h5" sx={{ color: '#1976d2', mt: 1 }}>
                {loading ? '...' : formatCurrency(totalAmount)}
              </Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </>
  );
}
