from services.templates import TEMPLATES


def render_template(template_key: str, **kwargs) -> str:
    template = TEMPLATES.get(template_key)
    if template is None:
        raise KeyError(f"Template not found: {template_key}")
    return template.format(**kwargs)