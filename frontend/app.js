document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.tab').forEach(tab => {
        tab.addEventListener('click', () => {
            const tabName = tab.dataset.tab;
            
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
            
            tab.classList.add('active');
            document.getElementById(`${tabName}-tab`).classList.add('active');
        });
    });

document.getElementById('file-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const fileInput = document.getElementById('file-input');
    const fieldInput = document.getElementById('field-input');
    
    if (!fileInput.files[0]) {
        showError('Выберите файл');
        return;
    }
    
    const formData = new FormData();
    formData.append('file', fileInput.files[0]);
    
    try {
        const response = await fetch(`/api/upload?field=${fieldInput.value}`, {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        handleResponse(data);
    } catch (error) {
        showError(`Ошибка соединения: ${error.message}`);
    }
});

document.getElementById('manual-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const dataInput = document.getElementById('manual-data');
    const fieldInput = document.getElementById('manual-field');
    
    try {
        const data = JSON.parse(dataInput.value);
        
        const response = await fetch('/api/calculate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                data: data,
                field: fieldInput.value
            })
        });
        
        const result = await response.json();
        handleResponse(result);
    } catch (error) {
        if (error instanceof SyntaxError) {
            showError('Некорректный JSON формат');
        } else {
            showError(`Ошибка: ${error.message}`);
        }
    }
});

function handleResponse(data) {
    if (data.success) {
        showResults(data.results);
    } else {
        showError(data.error);
    }
}

function showResults(results) {
    const resultsDiv = document.getElementById('results');
    const resultsContent = document.getElementById('results-content');
    const errorDiv = document.getElementById('error');
    
    errorDiv.classList.add('hidden');
    
    resultsContent.innerHTML = `
        <table class="results-table">
            <thead>
                <tr>
                    <th>Показатель</th>
                    <th>Значение</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Количество элементов</td>
                    <td>${results.count}</td>
                </tr>
                <tr>
                    <td>Сумма</td>
                    <td>${results.total}</td>
                </tr>
                <tr>
                    <td>Среднее значение</td>
                    <td>${results.average}</td>
                </tr>
                <tr>
                    <td>Медиана</td>
                    <td>${results.median}</td>
                </tr>
                <tr>
                    <td>Стандартное отклонение</td>
                    <td>${results.std_deviation}</td>
                </tr>
                <tr>
                    <td>Минимум</td>
                    <td>${results.min}</td>
                </tr>
                <tr>
                    <td>Максимум</td>
                    <td>${results.max}</td>
                </tr>
            </tbody>
        </table>
    `;
    
    resultsDiv.classList.remove('hidden');
}

function showError(message) {
    const resultsDiv = document.getElementById('results');
    const errorDiv = document.getElementById('error');
    const errorMessage = document.getElementById('error-message');
    
    resultsDiv.classList.add('hidden');
    errorMessage.textContent = message;
    errorDiv.classList.remove('hidden');
}
});