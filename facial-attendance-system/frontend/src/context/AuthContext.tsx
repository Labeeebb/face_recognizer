import React, { createContext, useContext, useState, useEffect } from 'react';

interface AuthContextType {
  user: any; // Replace 'any' with a specific user type if available
  login: (userData: any) => void; // Replace 'any' with a specific type for user data
  logout: () => void;
  isAuthenticated: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<any>(null); // Replace 'any' with a specific user type if available
  const isAuthenticated = !!user;

  const login = (userData: any) => { // Replace 'any' with a specific type for user data
    setUser(userData);
    // Additional login logic (e.g., storing token) can be added here
  };

  const logout = () => {
    setUser(null);
    // Additional logout logic (e.g., removing token) can be added here
  };

  useEffect(() => {
    // Logic to check if user is already logged in (e.g., from local storage) can be added here
  }, []);

  return (
    <AuthContext.Provider value={{ user, login, logout, isAuthenticated }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};