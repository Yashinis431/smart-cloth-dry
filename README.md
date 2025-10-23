# Smart Cloth Drying Predictor

An AI-powered web application that predicts cloth drying times based on weather conditions, fabric type, and thickness.

## Features

- 🌤️ **Real-time Weather Integration**: Fetches current weather data for accurate predictions
- 🧠 **AI-Powered Predictions**: Machine learning model for drying time estimation
- 👤 **User Authentication**: Secure login and registration system
- 📊 **Prediction History**: Track and analyze your drying predictions
- 📱 **Responsive Design**: Works perfectly on all devices
- 🎨 **Beautiful UI**: Modern, animated interface with gradient backgrounds

## Quick Setup

### 1. Clone and Install
```bash
npm install
```

### 2. Set up Supabase Database

#### Option A: Use the "Connect to Supabase" Button
1. Click the "Connect to Supabase" button in the top right of the app
2. Follow the setup wizard to create your Supabase project

#### Option B: Manual Setup
1. Go to [supabase.com](https://supabase.com) and create a free account
2. Create a new project
3. Go to Settings → API to get your project URL and anon key
4. Update the `.env` file with your credentials:

```env
VITE_SUPABASE_URL=https://your-project-id.supabase.co
VITE_SUPABASE_ANON_KEY=your-anon-key-here
```

### 3. Database Schema
The database schema will be automatically created when you first run the app. It includes:
- User authentication (handled by Supabase Auth)
- Predictions table with user data and history
- Row Level Security (RLS) for data protection

### 4. Run the Application
```bash
npm run dev
```

## Project Structure

```
src/
├── components/           # React components
│   ├── Auth/            # Authentication components
│   ├── WeatherDisplay.tsx
│   ├── PredictionForm.tsx
│   ├── ResultsDisplay.tsx
│   └── HistoryChart.tsx
├── contexts/            # React contexts
│   └── AuthContext.tsx  # Authentication state management
├── services/            # API services
│   ├── weatherService.ts
│   ├── predictionService.ts
│   └── databaseService.ts
├── lib/                 # Utilities
│   └── supabase.ts      # Supabase client configuration
└── types/               # TypeScript type definitions
```

## How It Works

1. **Weather Data**: The app fetches current weather conditions (temperature, humidity, wind speed)
2. **User Input**: Users select fabric type and thickness
3. **AI Prediction**: Machine learning algorithm calculates optimal drying time
4. **Results**: Display prediction with efficiency score and recommendations
5. **History**: Save predictions to user's personal history (requires login)

## Fabric Types Supported

- **Cotton**: Standard drying time, good for everyday clothes
- **Synthetic**: Faster drying, moisture-wicking materials
- **Wool**: Slower drying, requires gentle conditions
- **Linen**: Moderate drying time, breathable fabric
- **Denim**: Slower drying due to thickness
- **Silk**: Delicate fabric with moderate drying time

## Database Schema

### Predictions Table
```sql
CREATE TABLE predictions (
  id uuid PRIMARY KEY,
  user_id uuid REFERENCES auth.users(id),
  fabric_type text NOT NULL,
  thickness numeric NOT NULL,
  temperature numeric NOT NULL,
  humidity numeric NOT NULL,
  wind_speed numeric NOT NULL,
  drying_time numeric NOT NULL,
  status text NOT NULL,
  efficiency numeric NOT NULL,
  created_at timestamptz DEFAULT now()
);
```

## Environment Variables

Create a `.env` file in the root directory:

```env
VITE_SUPABASE_URL=your_supabase_project_url
VITE_SUPABASE_ANON_KEY=your_supabase_anon_key
```

## Technologies Used

- **Frontend**: React, TypeScript, Tailwind CSS
- **Backend**: Supabase (PostgreSQL + Auth)
- **Build Tool**: Vite
- **Icons**: Lucide React
- **Styling**: Tailwind CSS with custom animations

## Features in Detail

### Authentication System
- Email/password registration and login
- Email confirmation for new accounts
- Secure session management
- User profile with account management

### Prediction Algorithm
The drying time calculation considers:
- **Temperature**: Higher temperatures speed up evaporation
- **Humidity**: Lower humidity increases drying efficiency
- **Wind Speed**: Better airflow reduces drying time
- **Fabric Type**: Different materials have varying drying characteristics
- **Thickness**: Thicker fabrics take longer to dry

### Data Security
- Row Level Security (RLS) ensures users only see their own data
- All database queries are authenticated
- Secure API endpoints with proper validation

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues:
1. Check that your Supabase credentials are correct
2. Ensure your Supabase project has the required tables
3. Verify your internet connection for weather data
4. Check the browser console for detailed error messages

For additional help, please open an issue on the project repository.