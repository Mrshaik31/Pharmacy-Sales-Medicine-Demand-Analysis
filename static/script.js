document.addEventListener('DOMContentLoaded', () => {
    
    // Smooth scrolling for navigation
    document.querySelectorAll('.nav-links a').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
            // Update active state
            document.querySelectorAll('.nav-links li').forEach(li => li.classList.remove('active'));
            this.parentElement.classList.add('active');
        });
    });

    // Fetch Dashboard Data
    fetch('/analysis')
        .then(response => response.json())
        .then(data => {
            if(data.error) {
                console.error("Error loading data:", data.error);
                return;
            }
            
            // Update KPIs
            document.getElementById('kpi-sales').innerText = data.kpis.total_sales.toLocaleString();
            document.getElementById('kpi-revenue').innerText = '$' + data.kpis.total_revenue.toLocaleString(undefined, {minimumFractionDigits: 2, maximumFractionDigits: 2});
            document.getElementById('kpi-top-med').innerText = data.kpis.top_medicine;
            document.getElementById('kpi-low-stock').innerText = data.kpis.low_stock_count;
            document.getElementById('kpi-near-expiry').innerText = data.kpis.near_expiry_count;

            // Initialize Charts
            initRevenueChart(data.charts.months, data.charts.monthly_sales, data.charts.monthly_revenue);
            initTopMedsChart(data.charts.top_medicines.names, data.charts.top_medicines.sales);
            initSeasonChart(data.charts.seasonal_demand.seasons, data.charts.seasonal_demand.sales);
        })
        .catch(error => console.error("Error fetching analysis data:", error));

    // Handle Prediction Form
    const predictForm = document.getElementById('prediction-form');
    predictForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        const category = document.getElementById('category').value;
        const season = document.getElementById('season').value;
        const btn = document.querySelector('.btn-predict');
        
        btn.innerText = 'Predicting...';
        btn.disabled = true;

        fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ category, season })
        })
        .then(response => response.json())
        .then(data => {
            btn.innerText = 'Predict Demand';
            btn.disabled = false;
            
            if(data.error) {
                alert("Prediction Error: " + data.error);
                return;
            }

            // Show Result
            const resultBox = document.getElementById('prediction-result');
            document.getElementById('predicted-value').innerText = data.predicted_demand;
            document.getElementById('res-cat').innerText = data.category;
            document.getElementById('res-season').innerText = data.season;
            
            resultBox.classList.remove('hidden');
        })
        .catch(error => {
            console.error("Error predicting:", error);
            btn.innerText = 'Predict Demand';
            btn.disabled = false;
            alert("An error occurred during prediction.");
        });
    });
});

// Chart Colors
const colors = {
    teal: 'rgba(15, 118, 110, 0.8)',
    tealLight: 'rgba(20, 184, 166, 0.2)',
    blue: 'rgba(3, 105, 161, 0.8)',
    orange: 'rgba(217, 119, 6, 0.8)',
    purple: 'rgba(124, 58, 237, 0.8)',
    rose: 'rgba(225, 29, 72, 0.8)',
    indigo: 'rgba(79, 70, 229, 0.8)'
};

const pieColors = [colors.teal, colors.blue, colors.orange, colors.purple, colors.rose];

// Chart Configurations
function initRevenueChart(labels, salesData, revenueData) {
    const ctx = document.getElementById('revenueChart').getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Revenue ($)',
                    data: revenueData,
                    borderColor: colors.teal,
                    backgroundColor: colors.tealLight,
                    borderWidth: 2,
                    tension: 0.4,
                    fill: true,
                    yAxisID: 'y'
                },
                {
                    label: 'Sales (Units)',
                    data: salesData,
                    borderColor: colors.blue,
                    borderWidth: 2,
                    tension: 0.4,
                    yAxisID: 'y1'
                }
            ]
        },
        options: {
            responsive: true,
            interaction: {
                mode: 'index',
                intersect: false,
            },
            scales: {
                y: {
                    type: 'linear',
                    display: true,
                    position: 'left',
                    title: { display: true, text: 'Revenue ($)' }
                },
                y1: {
                    type: 'linear',
                    display: true,
                    position: 'right',
                    title: { display: true, text: 'Sales (Units)' },
                    grid: { drawOnChartArea: false }
                }
            }
        }
    });
}

function initTopMedsChart(labels, data) {
    const ctx = document.getElementById('topMedsChart').getContext('2d');
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Units Sold',
                data: data,
                backgroundColor: colors.blue,
                borderRadius: 4
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}

function initSeasonChart(labels, data) {
    const ctx = document.getElementById('seasonChart').getContext('2d');
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: data,
                backgroundColor: [colors.orange, colors.teal, colors.blue],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            cutout: '60%',
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
}
