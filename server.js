// Simple Node.js server for the Movie Recommendation Website
const http = require('http');
const fs = require('fs');
const path = require('path');

const hostname = '127.0.0.1';
const port = 3000;

// MIME types for different file extensions
const mimeTypes = {
    '.html': 'text/html',
    '.css': 'text/css',
    '.js': 'text/javascript',
    '.json': 'application/json',
    '.png': 'image/png',
    '.jpg': 'image/jpeg',
    '.jpeg': 'image/jpeg',
    '.gif': 'image/gif',
    '.svg': 'image/svg+xml',
    '.ico': 'image/x-icon',
    '.webmanifest': 'application/manifest+json'
};

// Create the server
const server = http.createServer((req, res) => {
    console.log(`Request received: ${req.url}`);
    
    // Handle service worker
    if (req.url === '/sw.js') {
        const swPath = path.join(process.cwd(), 'sw.js');
        fs.readFile(swPath, (error, content) => {
            if (error) {
                res.writeHead(404);
                res.end('Service Worker not found');
            } else {
                res.writeHead(200, { 
                    'Content-Type': 'application/javascript',
                    'Service-Worker-Allowed': '/'
                });
                res.end(content, 'utf-8');
            }
        });
        return;
    }
    
    // Handle manifest.json
    if (req.url === '/manifest.json') {
        const manifestPath = path.join(process.cwd(), 'manifest.json');
        fs.readFile(manifestPath, (error, content) => {
            if (error) {
                res.writeHead(404);
                res.end('Manifest not found');
            } else {
                res.writeHead(200, { 'Content-Type': 'application/manifest+json' });
                res.end(content, 'utf-8');
            }
        });
        return;
    }
    
    // Handle the root URL
    let filePath = req.url === '/' ? '/index.html' : req.url;
    filePath = path.join(process.cwd(), filePath);
    
    // Get the file extension
    const extname = String(path.extname(filePath)).toLowerCase();
    const contentType = mimeTypes[extname] || 'application/octet-stream';
    
    // Set cache headers for static assets
    const cacheHeaders = {};
    if (extname === '.jpg' || extname === '.jpeg' || extname === '.png' || extname === '.gif') {
        cacheHeaders['Cache-Control'] = 'public, max-age=31536000'; // 1 year
    } else if (extname === '.css' || extname === '.js') {
        cacheHeaders['Cache-Control'] = 'public, max-age=86400'; // 1 day
    }
    
    // Read the file
    fs.readFile(filePath, (error, content) => {
        if (error) {
            if (error.code === 'ENOENT') {
                // File not found
                fs.readFile(path.join(process.cwd(), '404.html'), (err, notFoundContent) => {
                    if (err) {
                        res.writeHead(404, { 'Content-Type': 'text/html' });
                        res.end('<h1>404 Not Found</h1>', 'utf-8');
                    } else {
                        res.writeHead(404, { 'Content-Type': 'text/html' });
                        res.end(notFoundContent, 'utf-8');
                    }
                });
            } else {
                // Server error
                res.writeHead(500);
                res.end(`Server Error: ${error.code}`);
            }
        } else {
            // Success
            res.writeHead(200, { 
                'Content-Type': contentType,
                ...cacheHeaders
            });
            res.end(content, 'utf-8');
        }
    });
});

// Start the server
server.listen(port, hostname, () => {
    console.log(`Movie Recommendation Website Server running at http://${hostname}:${port}/`);
    console.log(`Open your browser and go to http://${hostname}:${port}/ to view the website`);
});