import { useEffect, useState } from "react";
import { Line } from "react-chartjs-2";
import { Chart as ChartJS, LineElement, CategoryScale, LinearScale, PointElement } from "chart.js";

ChartJS.register(LineElement, CategoryScale, LinearScale, PointElement);

function App() {
  const [chartData, setChartData] = useState(null);

useEffect(() => {
  const interval = setInterval(async () => {
    try {
      const res = await fetch("http://localhost:8000/api/data");
      const data = await res.json();

      if (data && data.labels && data.values) {
        setChartData({
          labels: data.labels,
          datasets: [
            {
              label: "My Dataset",
              data: data.values,
              borderColor: "rgb(75, 192, 192)",
              backgroundColor: "rgba(75, 192, 192, 0.2)",
            },
          ],
        });
      } else {
        console.log("Not trading time");
      }
    } catch (error) {
      console.error(error);
    }
  }, 3000);

  return () => clearInterval(interval);
}, []);

  return (
    <div className="flex justify-center items-center h-screen bg-gray-100">
      <div className="w-2/3 bg-white p-6 rounded-2xl shadow-lg">
        <h1 className="text-2xl font-bold text-center mb-4">📊 Biểu đồ từ Python API</h1>
        {chartData ? <Line data={chartData} /> : <p className="text-center">Loading...</p>}
      </div>
    </div>
  );
}

export default App;

