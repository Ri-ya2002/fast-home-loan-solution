from flask import Flask, render_template, Response, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


# Robots.txt - Technical SEO
@app.route('/robots.txt')
def robots():
    content = f"""User-agent: *
Allow: /
Sitemap: {request.url_root}sitemap.xml
"""
    return Response(content, mimetype='text/plain')


# Sitemap.xml - Technical SEO
@app.route('/sitemap.xml')
def sitemap():
    content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url>
        <loc>{request.url_root}</loc>
    </url>
</urlset>
"""
    return Response(content, mimetype='application/xml')


if __name__ == '__main__':
    app.run(debug=True)