import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import {
  Box,
  TextField,
  MenuItem,
  Button,
  CircularProgress,
  Alert,
} from '@mui/material';
import { EXPENSE_CATEGORIES } from '../../utils/constants';

const expenseSchema = z.object({
  title: z.string().min(1, 'Title is required').max(200),
  category: z.string().min(1, 'Category is required'),
  amount: z.coerce.number().gt(0, 'Amount must be greater than 0'),
  currency: z.string().default('INR'),
  description: z.string().min(1, 'Description is required').max(2000),
  receipt_number: z.string().optional(),
  expense_date: z.string().min(1, 'Expense date is required'),
});

type ExpenseFormData = z.infer<typeof expenseSchema>;

interface ExpenseFormProps {
  onSubmit: (data: ExpenseFormData) => Promise<void>;
  loading: boolean;
  error: string | null;
}

export default function ExpenseForm({ onSubmit, loading, error }: ExpenseFormProps) {
  const {
    control,
    handleSubmit,
    formState: { errors },
  } = useForm<ExpenseFormData>({
    resolver: zodResolver(expenseSchema),
    defaultValues: {
      title: '',
      category: '',
      amount: 0,
      currency: 'INR',
      description: '',
      receipt_number: '',
      expense_date: '',
    },
  });

  return (
    <Box component="form" onSubmit={handleSubmit(onSubmit)} sx={{ maxWidth: 600 }}>
      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
      )}

      <Controller
        name="title"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Title"
            fullWidth
            margin="normal"
            error={!!errors.title}
            helperText={errors.title?.message}
          />
        )}
      />

      <Controller
        name="category"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            select
            label="Category"
            fullWidth
            margin="normal"
            error={!!errors.category}
            helperText={errors.category?.message}
          >
            {EXPENSE_CATEGORIES.map((c) => (
              <MenuItem key={c.value} value={c.value}>
                {c.label}
              </MenuItem>
            ))}
          </TextField>
        )}
      />

      <Controller
        name="amount"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Amount"
            type="number"
            fullWidth
            margin="normal"
            error={!!errors.amount}
            helperText={errors.amount?.message}
            inputProps={{ step: '0.01', min: '0.01' }}
          />
        )}
      />

      <Controller
        name="currency"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Currency"
            fullWidth
            margin="normal"
            error={!!errors.currency}
            helperText={errors.currency?.message}
          />
        )}
      />

      <Controller
        name="expense_date"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Expense Date"
            type="date"
            fullWidth
            margin="normal"
            InputLabelProps={{ shrink: true }}
            error={!!errors.expense_date}
            helperText={errors.expense_date?.message}
          />
        )}
      />

      <Controller
        name="receipt_number"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Receipt Number"
            fullWidth
            margin="normal"
            error={!!errors.receipt_number}
            helperText={errors.receipt_number?.message}
          />
        )}
      />

      <Controller
        name="description"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Description"
            fullWidth
            multiline
            rows={4}
            margin="normal"
            error={!!errors.description}
            helperText={errors.description?.message}
          />
        )}
      />

      <Button
        type="submit"
        variant="contained"
        sx={{ mt: 2 }}
        disabled={loading}
        startIcon={loading ? <CircularProgress size={20} /> : null}
      >
        {loading ? 'Submitting...' : 'Submit Expense Claim'}
      </Button>
    </Box>
  );
}
