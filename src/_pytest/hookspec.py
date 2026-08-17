from pluggy import HookspecMarker

from _pytest.deprecated import PYTEST_LOGWARNING

hookspec = HookspecMarker("pytest")



@hookspec(historic=True)
def pytest_addhooks(pluginmanager):
    pass


@hookspec(historic=True)
def pytest_plugin_registered(plugin, manager):
    pass


@hookspec(historic=True)
def pytest_addoption(parser):
    pass


@hookspec(historic=True)
def pytest_configure(config):
    pass




@hookspec(firstresult=True)
def pytest_cmdline_parse(pluginmanager, args):
    pass


def pytest_cmdline_preparse(config, args):
    pass


@hookspec(firstresult=True)
def pytest_cmdline_main(config):
    pass


def pytest_load_initial_conftests(early_config, parser, args):
    pass




@hookspec(firstresult=True)
def pytest_collection(session):
    pass


def pytest_collection_modifyitems(session, config, items):
    pass


def pytest_collection_finish(session):
    pass


@hookspec(firstresult=True)
def pytest_ignore_collect(path, config):
    pass


@hookspec(firstresult=True)
def pytest_collect_directory(path, parent):
    pass


def pytest_collect_file(path, parent):
    pass




def pytest_collectstart(collector):
    pass


def pytest_itemcollected(item):
    pass


def pytest_collectreport(report):
    pass


def pytest_deselected(items):
    pass


@hookspec(firstresult=True)
def pytest_make_collect_report(collector):
    pass




@hookspec(firstresult=True)
def pytest_pycollect_makemodule(path, parent):
    pass


@hookspec(firstresult=True)
def pytest_pycollect_makeitem(collector, name, obj):
    pass


@hookspec(firstresult=True)
def pytest_pyfunc_call(pyfuncitem):
    pass


def pytest_generate_tests(metafunc):
    pass


@hookspec(firstresult=True)
def pytest_make_parametrize_id(config, val, argname):
    pass




@hookspec(firstresult=True)
def pytest_runtestloop(session):
    pass


def pytest_itemstart(item, node):
    pass


@hookspec(firstresult=True)
def pytest_runtest_protocol(item, nextitem):
    pass


def pytest_runtest_logstart(nodeid, location):
    pass


def pytest_runtest_logfinish(nodeid, location):
    pass


def pytest_runtest_setup(item):
    pass


def pytest_runtest_call(item):
    pass


def pytest_runtest_teardown(item, nextitem):
    pass


@hookspec(firstresult=True)
def pytest_runtest_makereport(item, call):
    pass


def pytest_runtest_logreport(report):
    pass


@hookspec(firstresult=True)
def pytest_report_to_serializable(config, report):
    pass


@hookspec(firstresult=True)
def pytest_report_from_serializable(config, data):
    pass




@hookspec(firstresult=True)
def pytest_fixture_setup(fixturedef, request):
    pass


def pytest_fixture_post_finalizer(fixturedef, request):
    pass




def pytest_sessionstart(session):
    pass


def pytest_sessionfinish(session, exitstatus):
    pass


def pytest_unconfigure(config):
    pass




def pytest_assertrepr_compare(config, op, left, right):
    pass




def pytest_report_header(config, startdir):
    pass


def pytest_report_collectionfinish(config, startdir, items):
    pass


@hookspec(firstresult=True)
def pytest_report_teststatus(report, config):
    pass


def pytest_terminal_summary(terminalreporter, exitstatus, config):
    pass


@hookspec(historic=True, warn_on_impl=PYTEST_LOGWARNING)
def pytest_logwarning(message, code, nodeid, fslocation):
    pass


@hookspec(historic=True)
def pytest_warning_captured(warning_message, when, item):
    pass




@hookspec(firstresult=True)
def pytest_doctest_prepare_content(content):
    pass




def pytest_internalerror(excrepr, excinfo):
    pass


def pytest_keyboard_interrupt(excinfo):
    pass


def pytest_exception_interact(node, call, report):
    pass


def pytest_enter_pdb(config, pdb):
    pass


def pytest_leave_pdb(config, pdb):
    pass
