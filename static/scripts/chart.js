const chart = document.querySelector("#usageChart");

if (chart) {

    const urlUses = Number(chart.dataset.url);
    const domainUses = Number(chart.dataset.domain);
    const hashUses = Number(chart.dataset.hash);
    const generatorUses = Number(chart.dataset.generator);
    const strengthUses = Number(chart.dataset.strength);

    new Chart(chart, {

        type: "bar",

        data: {

            labels: [
                "URL Checker",
                "Domain Checker",
                "Hash Generator",
                "Password Generator",
                "Password Strength"
            ],

            datasets: [{
                label: "Uses",

                data: [
                    urlUses,
                    domainUses,
                    hashUses,
                    generatorUses,
                    strengthUses
                ],

                backgroundColor: "#58d5ff",

                borderColor: "#58d5ff",

                borderWidth: 1,

                borderRadius: 5,

                barThickness: 28
            }]
        },

        options: {

            indexAxis: "y",

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {
                    display: false
                },

                tooltip: {
                    backgroundColor: "#0f1720",
                    borderColor: "#1f303d",
                    borderWidth: 1,
                    titleColor: "#f0f6fc",
                    bodyColor: "#aebdcc"
                }
            },

            scales: {

                x: {

                    beginAtZero: true,

                    ticks: {
                        color: "#718096",
                        precision: 0
                    },

                    grid: {
                        color: "#1f303d"
                    }

                },

                y: {

                    ticks: {
                        color: "#aebdcc"
                    },

                    grid: {
                        display: false
                    }

                }

            }
        }

    });

}
