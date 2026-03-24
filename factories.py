import drawpyo
from styles import SS_STYLE, SPINE_STYLE, POD_STYLE, LEAF_STYLE, SERVER_STYLE


def make_ss(page, device, *, pos, size):
    obj = drawpyo.diagram.Object(page=page)
    obj.value   = f"{device['name']}\n{device['loopback']}"
    obj.tooltip = (
        f"Hostname: {device['hostname']}\nModel: {device['model']}\n"
        f"Mgmt: {device['mgmt']}\nASN: {device['asn']}"
    )
    obj.tag             = "superspines"
    obj.width, obj.height = size
    obj.position        = pos
    obj.apply_style_string(SS_STYLE)
    return obj


def make_spine(page, device, group, *, pos, size):
    obj = drawpyo.diagram.Object(page=page)
    obj.value   = f"{device['name']}\n{device['loopback']}"
    obj.tooltip = (
        f"Hostname: {device['name'].lower()}.dc1.example.com\n"
        f"Model: {device['model']}\nLoopback0: {device['loopback']}\n"
        f"Mgmt: {device['mgmt']}\nASN: {group['asn']}"
    )
    obj.tag             = "spines"
    obj.width, obj.height = size
    obj.position        = pos
    obj.apply_style_string(SPINE_STYLE)
    return obj


def make_leaf(page, device, group, *, pos, size):
    obj = drawpyo.diagram.Object(page=page)
    obj.value   = f"{device['name']}\n{device['loopback']}"
    obj.tooltip = (
        f"Hostname: {device['name'].lower()}.dc1.example.com\n"
        f"Model: {device['model']}\nLoopback0: {device['loopback']}\n"
        f"Mgmt: {device['mgmt']}\nASN: {group['asn']}"
    )
    obj.tag             = "leaves"
    obj.width, obj.height = size
    obj.position        = pos
    obj.apply_style_string(LEAF_STYLE)
    return obj


def make_server(page, device, *, pos, size):
    obj = drawpyo.diagram.Object(page=page)
    obj.value   = f"{device['name']}\n{device['ip']}"
    obj.tooltip = f"IP: {device['ip']}"
    obj.tag             = "servers"
    obj.width, obj.height = size
    obj.position        = pos
    obj.apply_style_string(SERVER_STYLE)
    return obj


def make_pod_region(page, group, *, pos, size):
    obj = drawpyo.diagram.Object(page=page)
    obj.value           = f"{group['asn']} — {group['summary']}"
    obj.tag             = "autonomous-systems"
    obj.width, obj.height = size
    obj.position        = pos
    obj.apply_style_string(POD_STYLE)
    return obj


def make_edge(page, source, target, style, label=""):
    edge = drawpyo.diagram.Edge(page=page, source=source, target=target)
    edge.waypoints = "straight"
    edge.value     = label
    edge.apply_style_string(style)
    return edge
