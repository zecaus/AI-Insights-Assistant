import {
  BarChart, Bar, LineChart, Line, PieChart, Pie, Cell,
  XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts';

export default function ChartDisplay({ data }) {
  if (!data || !data.data || data.data.length === 0) return null;

  const { chart_type, data: chartData, x_key, y_keys, colors } = data;

  // Custom Tooltip
  const CustomTooltip = ({ active, payload, label }) => {
    if (active && payload && payload.length) {
      return (
        <div className="glass-panel" style={{ padding: '10px', fontSize: '0.8rem' }}>
          <p style={{ fontWeight: 'bold', marginBottom: '5px', color: '#fff' }}>{label}</p>
          {payload.map((entry, index) => (
            <p key={index} style={{ color: entry.color }}>
              {entry.name}: {typeof entry.value === 'number' ? entry.value.toLocaleString() : entry.value}
            </p>
          ))}
        </div>
      );
    }
    return null;
  };

  const renderChart = () => {
    switch (chart_type) {
      case 'bar':
        return (
          <BarChart data={chartData} margin={{ top: 5, right: 20, bottom: 25, left: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" vertical={false} />
            <XAxis dataKey={x_key} stroke="#9898b0" fontSize={10} tickMargin={10} angle={-45} textAnchor="end" height={60} />
            <YAxis stroke="#9898b0" fontSize={10} tickFormatter={(val) => val >= 1000000 ? `${(val/1000000).toFixed(1)}M` : val} />
            <Tooltip content={<CustomTooltip />} cursor={{ fill: 'rgba(255,255,255,0.05)' }} />
            <Legend wrapperStyle={{ fontSize: '10px' }} />
            {y_keys.map((key, i) => (
              <Bar key={key} dataKey={key} fill={colors[i]} radius={[4, 4, 0, 0]} />
            ))}
          </BarChart>
        );
      
      case 'line':
        return (
          <LineChart data={chartData} margin={{ top: 5, right: 20, bottom: 25, left: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" vertical={false} />
            <XAxis dataKey={x_key} stroke="#9898b0" fontSize={10} tickMargin={10} angle={-45} textAnchor="end" height={60} />
            <YAxis stroke="#9898b0" fontSize={10} tickFormatter={(val) => val >= 1000000 ? `${(val/1000000).toFixed(1)}M` : val} />
            <Tooltip content={<CustomTooltip />} />
            <Legend wrapperStyle={{ fontSize: '10px' }} />
            {y_keys.map((key, i) => (
              <Line key={key} type="monotone" dataKey={key} stroke={colors[i]} strokeWidth={3} dot={{ r: 4 }} activeDot={{ r: 6 }} />
            ))}
          </LineChart>
        );

      case 'pie':
        return (
          <PieChart margin={{ top: 0, right: 0, bottom: 0, left: 0 }}>
            <Tooltip content={<CustomTooltip />} />
            <Legend wrapperStyle={{ fontSize: '10px' }} layout="horizontal" verticalAlign="bottom" />
            <Pie
              data={chartData}
              cx="50%"
              cy="50%"
              innerRadius={60}
              outerRadius={80}
              paddingAngle={5}
              dataKey={y_keys[0]}
              nameKey={x_key}
            >
              {chartData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={entry.fill || colors[index % colors.length]} stroke="rgba(0,0,0,0.2)" />
              ))}
            </Pie>
          </PieChart>
        );

      default:
        return <div>Unsupported chart type: {chart_type}</div>;
    }
  };

  return (
    <ResponsiveContainer width="100%" height="100%">
      {renderChart()}
    </ResponsiveContainer>
  );
}
