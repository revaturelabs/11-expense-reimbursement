import { Box, Typography, Paper, Grid, Divider, Skeleton } from '@mui/material';
import { Expense } from '../../types/expense.types';
import StatusChip from '../common/StatusChip';
import ErrorAlert from '../common/ErrorAlert';
import { formatDate, capitalize, formatCurrency } from '../../utils/formatters';

interface ExpenseDetailProps {
  data: Expense | null;
  loading: boolean;
  error: string | null;
}

export default function ExpenseDetail({ data, loading, error }: ExpenseDetailProps) {
  if (error) return <ErrorAlert message={error} />;
  if (loading) {
    return (
      <Paper sx={{ p: 3 }}>
        {Array.from({ length: 8 }).map((_, i) => (
          <Skeleton key={i} height={40} sx={{ mb: 1 }} />
        ))}
      </Paper>
    );
  }
  if (!data) return null;

  return (
    <Paper sx={{ p: 3 }}>
      <Typography variant="h6" gutterBottom>
        {data.expense_id}
      </Typography>
      <Divider sx={{ mb: 2 }} />
      <Grid container spacing={2}>
        <Grid item xs={12}>
          <Typography variant="subtitle2" color="text.secondary">
            Title
          </Typography>
          <Typography>{data.title}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Category
          </Typography>
          <Typography>{capitalize(data.category)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Amount
          </Typography>
          <Typography>{formatCurrency(data.amount, data.currency)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Status
          </Typography>
          <StatusChip status={data.status} />
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Currency
          </Typography>
          <Typography>{data.currency}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Expense Date
          </Typography>
          <Typography>{data.expense_date}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Receipt Number
          </Typography>
          <Typography>{data.receipt_number || 'N/A'}</Typography>
        </Grid>
        <Grid item xs={12}>
          <Typography variant="subtitle2" color="text.secondary">
            Description
          </Typography>
          <Typography sx={{ whiteSpace: 'pre-wrap' }}>{data.description}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Created By
          </Typography>
          <Typography>{data.created_by_name}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Created At
          </Typography>
          <Typography>{formatDate(data.created_at)}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Last Updated
          </Typography>
          <Typography>{formatDate(data.updated_at)}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Version
          </Typography>
          <Typography>{data.version}</Typography>
        </Grid>
      </Grid>
    </Paper>
  );
}
