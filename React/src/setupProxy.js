const { createProxyMiddleware } = require('http-proxy-middleware');

module.exports = function (app) {
    app.use(
        '/api',
        createProxyMiddleware({
            target: 'https://coreerp.sogfusion.com',
            changeOrigin: true,
        })
    );
};
