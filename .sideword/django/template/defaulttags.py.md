---
style: plain
---

## <module> {doc}
Default tags used by the template system, available to all templates.

## AutoEscapeControlNode {doc}
Implements the actions of the autoescape tag.

## CsrfTokenNode.render#if:csrf_token/else/if:settings.DEBUG {lead}
It's very probable that the token is missing because of
misconfiguration, so we raise a warning

## CycleNode.render#if:self not in context.render_context/assign:context.render_context[self] {lead}
First time the node is rendered in template

## CycleNode.reset {doc}

        Reset the cycle iteration back to the beginning.
        

## FilterNode.render#with:context.push(var=output) {lead}
Apply filters.

## ForNode.render#with:context.push()/assign:loop_dict {lead}
Create a forloop value in the context.  We'll update counters on each
iteration just below.

## ForNode.render#with:context.push()/for:i, item in enumerate(values)/assign:loop_dict['counter0'] {lead}
Shortcuts for current loop iteration number.

## ForNode.render#with:context.push()/for:i, item in enumerate(values)/assign:loop_dict['revcounter'] {lead}
Reverse counter iteration numbers.

## ForNode.render#with:context.push()/for:i, item in enumerate(values)/assign:loop_dict['first'] {lead}
Boolean values designating first and last times through loop.

## ForNode.render#with:context.push()/for:i, item in enumerate(values)/if:unpack/try {lead}
If there are multiple loop variables, unpack the item into
them.

## ForNode.render#with:context.push()/for:i, item in enumerate(values)/if:unpack/try/except:TypeError {trail}
not an iterable

## ForNode.render#with:context.push()/for:i, item in enumerate(values)/if:unpack/if:num_loopvars != len_item {lead}
Check loop variable count before unpacking

## ForNode.render#with:context.push()/for:i, item in enumerate(values)/if:pop_context/call:context.pop {lead}
The loop variables were pushed on to the context so pop them
off again. This is necessary because the tag lets the length
of loopvars differ to the length of each set of items and we
don't want to leave any vars from the previous loop on the
context.

## IfChangedNode.render#assign:state_frame {lead}
Init state storage

## IfChangedNode.render#try/if:self._varlist/assign:compare_to {lead}
Consider multiple parameters.  This automatically behaves
like an OR evaluation of the multiple variables.

## IfChangedNode.render#try/if:self._varlist/else/assign:compare_to {lead}
The "{% ifchanged %}" syntax (without any variables) compares the rendered output.

## IfChangedNode.render#if:compare_to != state_frame[self]/return {lead}
render true block if not already rendered

## IfChangedNode._get_context_stack_frame#if:'forloop' in context {lead}
The Context object behaves like a stack where each template tag can create a new scope.
Find the place where to store the state to detect changes.

## IfChangedNode._get_context_stack_frame#if:'forloop' in context/return {lead}
Ifchanged is bound to the local for loop.
When there is a loop-in-loop, the state is bound to the inner loop,
so it resets when the outer loop continues.

## IfChangedNode._get_context_stack_frame#if:'forloop' in context/else/return {lead}
Using ifchanged outside loops. Effectively this is a no-op because the state is associated with 'self'.

## IfNode.render#for:condition, nodelist in self.conditions_nodelists/if:condition is not None {trail}
if / elif clause

## IfNode.render#for:condition, nodelist in self.conditions_nodelists/if:condition is not None/else {trail}
else clause

## RegroupNode.resolve_expression#assign:context[self.var_name] {lead}
This method is called for each object in self.target. See regroup()
for the reason why we temporarily put the object in the context.

## RegroupNode.render#if:obj_list is None/assign:context[self.var_name] {lead}
target variable wasn't found in context; fail silently.

## RegroupNode.render#assign:context[self.var_name] {lead}
List of dictionaries in the format:
{'grouper': 'key', 'list': [list of contents]}.

## URLNode.render#assign:url {lead}
Try to look up the URL. If it fails, raise NoReverseMatch unless the
{% url ... as var %} construct is used, in which case return nothing.

## WithNode.extra_context {lead}
var and name are legacy attributes, being left in case they are used
by third-party subclasses of this Node.

## autoescape {doc}

    Force autoescape behavior for this block.
    

## autoescape#assign:args {lead}
token.split_contents() isn't useful here because this tag doesn't accept variable as arguments

## comment {doc}

    Ignores everything between ``{% comment %}`` and ``{% endcomment %}``.
    

## cycle {doc}

    Cycles among the given strings each time this tag is encountered.

    Within a loop, cycles among the given strings each time through
    the loop::

        {% for o in some_list %}
            <tr class="{% cycle 'row1' 'row2' %}">
                ...
            </tr>
        {% endfor %}

    Outside of a loop, give the values a unique name the first time you call
    it, then use that name each successive time through::

            <tr class="{% cycle 'row1' 'row2' 'row3' as rowcolors %}">...</tr>
            <tr class="{% cycle rowcolors %}">...</tr>
            <tr class="{% cycle rowcolors %}">...</tr>

    You can use any number of values, separated by spaces. Commas can also
    be used to separate values; if a comma is used, the cycle values are
    interpreted as literal strings.

    The optional flag "silent" can be used to prevent the cycle declaration
    from returning any value::

        {% for o in some_list %}
            {% cycle 'row1' 'row2' as rowcolors silent %}
            <tr class="{{ rowcolors }}">{% include "subtemplate.html " %}</tr>
        {% endfor %}
    

## cycle#param:parser {post}
Note: This returns the exact same node on each {% cycle name %} call;
that is, the node object returned from {% cycle a b c as name %} and the
one returned from {% cycle name %} are the exact same object. This
shouldn't cause problems (heh), but if it does, now you know.

Ugly hack warning: This stuffs the named template dict into parser so
that names are only unique within each template (as opposed to using
a global variable, which would make cycle names have to be unique across
*all* templates.

It keeps the last node in the parser to be able to reset it with
{% resetcycle %}.

## cycle#if:len(args) == 2/assign:name {lead}
{% cycle foo %} case.

## cycle#if:len(args) > 4/if:args[-3] == "as" {lead}
{% cycle ... as foo [silent] %} case.

## debug {doc}

    Outputs a whole load of debugging information, including the current
    context and imported modules.

    Sample usage::

        <pre>
            {% debug %}
        </pre>
    

## do_filter {doc}

    Filters the contents of the block through variable filters.

    Filters can also be piped through each other, and they can have
    arguments -- just like in variable syntax.

    Sample usage::

        {% filter force_escape|lower %}
            This text will be HTML-escaped, and will appear in lowercase.
        {% endfilter %}

    Note that the ``escape`` and ``safe`` filters are not acceptable arguments.
    Instead, use the ``autoescape`` tag to manage autoescaping for blocks of
    template code.
    

## do_filter#assign:_, rest {lead}
token.split_contents() isn't useful here because this tag doesn't accept variable as arguments

## firstof {doc}

    Outputs the first variable passed that is not False.

    Outputs nothing if all the passed variables are False.

    Sample usage::

        {% firstof var1 var2 var3 as myvar %}

    This is equivalent to::

        {% if var1 %}
            {{ var1 }}
        {% elif var2 %}
            {{ var2 }}
        {% elif var3 %}
            {{ var3 }}
        {% endif %}

    but obviously much cleaner!

    You can also use a literal string as a fallback value in case all
    passed variables are False::

        {% firstof var1 var2 var3 "fallback value" %}

    If you want to disable auto-escaping of variables you can use::

        {% autoescape off %}
            {% firstof var1 var2 var3 "<strong>fallback value</strong>" %}
        {% autoescape %}

    Or if only some variables should be escaped, you can use::

        {% firstof var1 var2|safe var3 "<strong>fallback value</strong>"|safe %}
    

## do_for {doc}

    Loops over each item in an array.

    For example, to display a list of athletes given ``athlete_list``::

        <ul>
        {% for athlete in athlete_list %}
            <li>{{ athlete.name }}</li>
        {% endfor %}
        </ul>

    You can loop over a list in reverse by using
    ``{% for obj in list reversed %}``.

    You can also unpack multiple values from a two-dimensional array::

        {% for key,value in dict.items %}
            {{ key }}: {{ value }}
        {% endfor %}

    The ``for`` tag can take an optional ``{% empty %}`` clause that will
    be displayed if the given array is empty or could not be found::

        <ul>
          {% for athlete in athlete_list %}
            <li>{{ athlete.name }}</li>
          {% empty %}
            <li>Sorry, no athletes in this list.</li>
          {% endfor %}
        <ul>

    The above is equivalent to -- but shorter, cleaner, and possibly faster
    than -- the following::

        <ul>
          {% if athlete_list %}
            {% for athlete in athlete_list %}
              <li>{{ athlete.name }}</li>
            {% endfor %}
          {% else %}
            <li>Sorry, no athletes in this list.</li>
          {% endif %}
        </ul>

    The for loop sets a number of variables available within the loop:

        ==========================  ================================================
        Variable                    Description
        ==========================  ================================================
        ``forloop.counter``         The current iteration of the loop (1-indexed)
        ``forloop.counter0``        The current iteration of the loop (0-indexed)
        ``forloop.revcounter``      The number of iterations from the end of the
                                    loop (1-indexed)
        ``forloop.revcounter0``     The number of iterations from the end of the
                                    loop (0-indexed)
        ``forloop.first``           True if this is the first time through the loop
        ``forloop.last``            True if this is the last time through the loop
        ``forloop.parentloop``      For nested loops, this is the loop "above" the
                                    current one
        ==========================  ================================================
    

## ifequal {doc}

    Outputs the contents of the block if the two arguments equal each other.

    Examples::

        {% ifequal user.id comment.user_id %}
            ...
        {% endifequal %}

        {% ifnotequal user.id comment.user_id %}
            ...
        {% else %}
            ...
        {% endifnotequal %}
    

## ifnotequal {doc}

    Outputs the contents of the block if the two arguments are not equal.
    See ifequal.
    

## TemplateLiteral.text {trail}
for better error messages

## do_if {doc}

    The ``{% if %}`` tag evaluates a variable, and if that variable is "true"
    (i.e., exists, is not empty, and is not a false boolean value), the
    contents of the block are output:

    ::

        {% if athlete_list %}
            Number of athletes: {{ athlete_list|count }}
        {% elif athlete_in_locker_room_list %}
            Athletes should be out of the locker room soon!
        {% else %}
            No athletes.
        {% endif %}

    In the above, if ``athlete_list`` is not empty, the number of athletes will
    be displayed by the ``{{ athlete_list|count }}`` variable.

    As you can see, the ``if`` tag may take one or several `` {% elif %}``
    clauses, as well as an ``{% else %}`` clause that will be displayed if all
    previous conditions fail. These clauses are optional.

    ``if`` tags may use ``or``, ``and`` or ``not`` to test a number of
    variables or to negate a given variable::

        {% if not athlete_list %}
            There are no athletes.
        {% endif %}

        {% if athlete_list or coach_list %}
            There are some athletes or some coaches.
        {% endif %}

        {% if athlete_list and coach_list %}
            Both athletes and coaches are available.
        {% endif %}

        {% if not athlete_list or coach_list %}
            There are no athletes, or there are some coaches.
        {% endif %}

        {% if athlete_list and not coach_list %}
            There are some athletes and absolutely no coaches.
        {% endif %}

    Comparison operators are also available, and the use of filters is also
    allowed, for example::

        {% if articles|length >= 5 %}...{% endif %}

    Arguments and operators _must_ have a space between them, so
    ``{% if 1>2 %}`` is not a valid if tag.

    All supported operators are: ``or``, ``and``, ``in``, ``not in``
    ``==``, ``!=``, ``>``, ``>=``, ``<`` and ``<=``.

    Operator precedence follows Python.
    

## do_if#assign:bits {lead}
{% if ... %}

## do_if#while:token.contents.startswith('elif') {lead}
{% elif ... %} (repeatable)

## do_if#if:token.contents == 'else' {lead}
{% else %} (optional)

## do_if#if:token.contents != 'endif' {lead}
{% endif %}

## ifchanged {doc}

    Checks if a value has changed from the last iteration of a loop.

    The ``{% ifchanged %}`` block tag is used within a loop. It has two
    possible uses.

    1. Checks its own rendered contents against its previous state and only
       displays the content if it has changed. For example, this displays a
       list of days, only displaying the month if it changes::

            <h1>Archive for {{ year }}</h1>

            {% for date in days %}
                {% ifchanged %}<h3>{{ date|date:"F" }}</h3>{% endifchanged %}
                <a href="{{ date|date:"M/d"|lower }}/">{{ date|date:"j" }}</a>
            {% endfor %}

    2. If given one or more variables, check whether any variable has changed.
       For example, the following shows the date every time it changes, while
       showing the hour if either the hour or the date has changed::

            {% for date in days %}
                {% ifchanged date.date %} {{ date.date }} {% endifchanged %}
                {% ifchanged date.hour date.date %}
                    {{ date.hour }}
                {% endifchanged %}
            {% endfor %}
    

## load_from_library {doc}

    Return a subset of tags and filters from a library.
    

## load {doc}

    Loads a custom template tag library into the parser.

    For example, to load the template tags in
    ``django/templatetags/news/photos.py``::

        {% load news.photos %}

    Can also be used to load an individual tag/filter from
    a library::

        {% load byline from news %}
    

## load#assign:bits {lead}
token.split_contents() isn't useful here because this tag doesn't accept variable as arguments

## load#if:len(bits) >= 4 and bits[-2] == "from"/assign:name {lead}
from syntax is used; load individual tags from the library

## load#if:len(bits) >= 4 and bits[-2] == "from"/else/for:name in bits[1:] {lead}
one or more libraries are specified; load and add them to the parser

## lorem {doc}

    Creates random Latin text useful for providing test data in templates.

    Usage format::

        {% lorem [count] [method] [random] %}

    ``count`` is a number (or variable) containing the number of paragraphs or
    words to generate (default is 1).

    ``method`` is either ``w`` for words, ``p`` for HTML paragraphs, ``b`` for
    plain-text paragraph blocks (default is ``b``).

    ``random`` is the word ``random``, which if given, does not use the common
    paragraph (starting "Lorem ipsum dolor sit amet, consectetuer...").

    Examples:

    * ``{% lorem %}`` will output the common "lorem ipsum" paragraph
    * ``{% lorem 3 p %}`` will output the common "lorem ipsum" paragraph
      and two random paragraphs each wrapped in HTML ``<p>`` tags
    * ``{% lorem 2 w random %}`` will output two random latin words
    

## lorem#assign:common {lead}
Random bit

## lorem#if:bits[-1] in ('w', 'p', 'b') {lead}
Method bit

## lorem#if:len(bits) > 1 {lead}
Count bit

## now {doc}

    Displays the date, formatted according to the given string.

    Uses the same format as PHP's ``date()`` function; see http://php.net/date
    for all the possible values.

    Sample usage::

        It is {% now "jS F Y H:i" %}
    

## regroup {doc}

    Regroups a list of alike objects by a common attribute.

    This complex tag is best illustrated by use of an example: say that
    ``musicians`` is a list of ``Musician`` objects that have ``name`` and
    ``instrument`` attributes, and you'd like to display a list that
    looks like:

        * Guitar:
            * Django Reinhardt
            * Emily Remler
        * Piano:
            * Lovie Austin
            * Bud Powell
        * Trumpet:
            * Duke Ellington

    The following snippet of template code would accomplish this dubious task::

        {% regroup musicians by instrument as grouped %}
        <ul>
        {% for group in grouped %}
            <li>{{ group.grouper }}
            <ul>
                {% for musician in group.list %}
                <li>{{ musician.name }}</li>
                {% endfor %}
            </ul>
        {% endfor %}
        </ul>

    As you can see, ``{% regroup %}`` populates a variable with a list of
    objects with ``grouper`` and ``list`` attributes. ``grouper`` contains the
    item that was grouped by; ``list`` contains the list of objects that share
    that ``grouper``. In this case, ``grouper`` would be ``Guitar``, ``Piano``
    and ``Trumpet``, and ``list`` is the list of musicians who play this
    instrument.

    Note that ``{% regroup %}`` does not work when the list to be grouped is not
    sorted by the key you are grouping by! This means that if your list of
    musicians was not sorted by instrument, you'd need to make sure it is sorted
    before using it, i.e.::

        {% regroup musicians|dictsort:"instrument" by instrument as grouped %}
    

## regroup#assign:expression {lead}
RegroupNode will take each item in 'target', put it in the context under
'var_name', evaluate 'var_name'.'expression' in the current context, and
group by the resulting value. After all items are processed, it will
save the final result in the context under 'var_name', thus clearing the
temporary values. This hack is necessary because the template engine
doesn't provide a context-aware equivalent of Python's getattr.

## resetcycle {doc}

    Resets a cycle tag.

    If an argument is given, resets the last rendered cycle tag whose name
    matches the argument, else resets the last rendered cycle tag (named or
    unnamed).
    

## spaceless {doc}

    Removes whitespace between HTML tags, including tab and newline characters.

    Example usage::

        {% spaceless %}
            <p>
                <a href="foo/">Foo</a>
            </p>
        {% endspaceless %}

    This example would return this HTML::

        <p><a href="foo/">Foo</a></p>

    Only space between *tags* is normalized -- not space between tags and text.
    In this example, the space around ``Hello`` won't be stripped::

        {% spaceless %}
            <strong>
                Hello
            </strong>
        {% endspaceless %}
    

## templatetag {doc}

    Outputs one of the bits used to compose template tags.

    Since the template system has no concept of "escaping", to display one of
    the bits used in template tags, you must use the ``{% templatetag %}`` tag.

    The argument tells which template bit to output:

        ==================  =======
        Argument            Outputs
        ==================  =======
        ``openblock``       ``{%``
        ``closeblock``      ``%}``
        ``openvariable``    ``{{``
        ``closevariable``   ``}}``
        ``openbrace``       ``{``
        ``closebrace``      ``}``
        ``opencomment``     ``{#``
        ``closecomment``    ``#}``
        ==================  =======
    

## templatetag#assign:bits {lead}
token.split_contents() isn't useful here because this tag doesn't accept variable as arguments

## url {doc}

    Return an absolute URL matching the given view with its parameters.

    This is a way to define links that aren't tied to a particular URL
    configuration::

        {% url "url_name" arg1 arg2 %}

        or

        {% url "url_name" name1=value1 name2=value2 %}

    The first argument is a django.conf.urls.url() name. Other arguments are
    space-separated values that will be filled in place of positional and
    keyword arguments in the URL. Don't mix positional and keyword arguments.
    All arguments for the URL must be present.

    For example, if you have a view ``app_name.views.client_details`` taking
    the client's id and the corresponding line in a URLconf looks like this::

        url('^client/(\d+)/$', views.client_details, name='client-detail-view')

    and this app's URLconf is included into the project's URLconf under some
    path::

        url('^clients/', include('app_name.urls'))

    then in a template you can create a link for a certain client like this::

        {% url "client-detail-view" client.id %}

    The URL will look like ``/clients/client/123/``.

    The first argument may also be the name of a template variable that will be
    evaluated to obtain the view name or the URL name, e.g.::

        {% with url_name="client-detail-view" %}
        {% url url_name client.id %}
        {% endwith %}
    

## verbatim {doc}

    Stops the template engine from rendering the contents of this block tag.

    Usage::

        {% verbatim %}
            {% don't process this %}
        {% endverbatim %}

    You can also designate a specific closing tag block (allowing the
    unrendered use of ``{% endverbatim %}``)::

        {% verbatim myblock %}
            ...
        {% endverbatim myblock %}
    

## widthratio {doc}

    For creating bar charts and such, this tag calculates the ratio of a given
    value to a maximum value, and then applies that ratio to a constant.

    For example::

        <img src="bar.png" alt="Bar"
             height="10" width="{% widthratio this_value max_value max_width %}" />

    If ``this_value`` is 175, ``max_value`` is 200, and ``max_width`` is 100,
    the image in the above example will be 88 pixels wide
    (because 175/200 = .875; .875 * 100 = 87.5 which is rounded up to 88).

    In some cases you might want to capture the result of widthratio in a
    variable. It can be useful for instance in a blocktrans like this::

        {% widthratio this_value max_value max_width as width %}
        {% blocktrans %}The width is: {{ width }}{% endblocktrans %}
    

## do_with {doc}

    Adds one or more values to the context (inside of this block) for caching
    and easy access.

    For example::

        {% with total=person.some_sql_method %}
            {{ total }} object{{ total|pluralize }}
        {% endwith %}

    Multiple values can be added to the context::

        {% with foo=1 bar=2 %}
            ...
        {% endwith %}

    The legacy format of ``{% with person.some_sql_method as total %}`` is
    still accepted.
    
