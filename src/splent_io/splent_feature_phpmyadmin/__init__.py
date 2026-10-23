from splent_framework.blueprints.base_blueprint import create_blueprint

phpmyadmin_bp = create_blueprint(__name__)


def init_feature(app):
    _register_menu(app)


def _register_menu(app):
    """phpMyAdmin in the Administration section, for administrators.

    phpMyAdmin is another container, on the host port inject_config read,
    so the entry is an address and not an endpoint, and it opens in a new
    tab, as the hook's link does, so the administrator keeps the
    application. An address has no screen whose roles it could take, and
    every signed-in account would see it, so it names its role: it opens
    the whole database. The layout.authenticated_sidebar hook in hooks.py
    draws the same link for the shells that still render slots; it stays
    for one minor, and a shell draws one or the other, never both.
    """
    from splent_framework.nav.menu_registry import register_menu_item

    port = app.config.get("PMA_HOST_PORT", "8081")
    register_menu_item(
        "phpmyadmin",
        "phpMyAdmin",
        href=f"http://localhost:{port}",
        icon="database",
        section="admin",
        order=110,
        roles="admin",
        external=True,
    )


def inject_context_vars(app):
    return {}
