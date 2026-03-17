// types.ts

export type ApiError = {
  message: string;
  statusCode: number;
  error: string;
};

export type ApiResponse<T> = {
  data: T;
  error?: ApiError;
};

export type Account = {
  id: string;
  name: string;
  email: string;
};

export type CreateAccount = {
  name: string;
  email: string;
};

export type UpdateAccount = {
  name?: string;
  email?: string;
};

export type AccountResponse = ApiResponse<Account>;

export type AccountsResponse = ApiResponse<Account[]>;