const express = require('express');
const cors = require('cors');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const app = express();
const PORT = 5000;

app.use(cors());
app.use(express.json());

// Path to Python script
// Adjust path relative to where server.js acts or where we run node
const PYTHON_SCRIPT_PATH = path.join(__dirname, '../ai_engine/predict.py');

// API Endpoint
app.post('/api/predict', (req, res) => {
    const inputData = req.body;
    
    console.log("Received data:", inputData);

    const pythonProcess = spawn('python', [PYTHON_SCRIPT_PATH, JSON.stringify(inputData)]);

    let result = '';
    let error = '';

    pythonProcess.stdout.on('data', (data) => {
        result += data.toString();
    });

    pythonProcess.stderr.on('data', (data) => {
        error += data.toString();
    });

    pythonProcess.on('close', (code) => {
        if (code !== 0) {
            console.error(`Python script exited with code ${code}`);
            console.error(`Error: ${error}`);
            return res.status(500).json({ error: 'Failed to process data', details: error });
        }

        try {
            const jsonResponse = JSON.parse(result);
            res.json(jsonResponse);
        } catch (e) {
            console.error("Failed to parse JSON from Python script:", result);
            res.status(500).json({ error: 'Invalid response from AI engine' });
        }
    });
});

app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
