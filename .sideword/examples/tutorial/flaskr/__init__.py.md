---
style: plain
---

## create_app {doc}
Create and configure an instance of the Flask application.

## create_app#call:app.config.from_mapping/arg:SECRET_KEY {lead}
a default secret that should be overridden by instance config

## create_app#call:app.config.from_mapping/arg:DATABASE {lead}
store the database in the instance folder

## create_app#if:test_config is None/call:app.config.from_pyfile {lead}
load the instance config, if it exists, when not testing

## create_app#if:test_config is None/else/call:app.config.update {lead}
load the test config if passed in

## create_app#try {lead}
ensure the instance folder exists

## create_app#import:flaskr~1 {lead}
register the database commands

## create_app#import:flaskr~2 {lead}
apply the blueprints to the app

## create_app#call:app.add_url_rule {lead}
make url_for('index') == url_for('blog.index')
in another app, you might define a separate main index here with
app.route, while giving the blog blueprint a url_prefix, but for
the tutorial the blog will be the main index
