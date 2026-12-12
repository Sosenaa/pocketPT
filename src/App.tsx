import { BrowserRouter, Routes, Route } from "react-router-dom";
import UserForm from "./components/UserForm";
import TrainingPlan from "./components/TrainingPlan";
import TrainingCoach from "./components/TrainingCoach";
import CoachingRoadmap from "./components/CoachingRoadmap";
import CoachingSandbox from "./components/CoachingSandbox";
import "bootstrap/dist/css/bootstrap.css";
import "./App.css";
import "./styles/dashboard.css";
import "./styles/shell.css";
import "./styles/diet.css";
import "./styles/training.css";
import "./styles/shopping.css";
import "./styles/tracking.css";
import Nav from "./components/Nav";
import Register from "./components/Register";
import Login from "./components/Login";
import Dashboard from "./components/Dashboard";
import Plan from "./components/Plan";
import DietPlan from "./components/DietPlan";
import ShoppingListPage from "./components/ShoppingListPage";
import Progress from "./components/Progress";
import PrivateAlpha from "./components/PrivateAlpha";

function App() {
  if (window.location.pathname === '/PrivateAlpha') return <PrivateAlpha />;
  return (
    <div className="pt-app-shell">
      <BrowserRouter>
        <Nav />
        <div className="pt-app-main">
        <Routes>
          <Route path="/" element={<Register />} />
          <Route path="/Register" element={<Register />} />
          <Route path="/UserForm" element={<UserForm />} />
          <Route path="/TrainingPlan" element={<TrainingPlan />} />
          <Route path="/TrainingCoach" element={<TrainingCoach />} />
          <Route path="/CoachingPreview" element={<CoachingRoadmap />} />
          <Route path="/CoachingSandbox" element={<CoachingSandbox />} />
          <Route path="/Login" element={<Login />} />
          <Route path="/Dashboard" element={<Dashboard />} />
          <Route path="/Plan" element={<Plan />} />
          <Route path="/DietPlan" element={<DietPlan />} />
          <Route path="/ShoppingList" element={<ShoppingListPage />} />
          <Route path="/Progress" element={<Progress />} />
        </Routes>
        </div>
      </BrowserRouter>
    </div>
  );
}

export default App;
