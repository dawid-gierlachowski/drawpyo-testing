import drawpyo
from factories import make_ss, make_spine, make_leaf, make_server, make_pod_region, make_edge
from styles import SS1_EDGE_STYLE, SS2_EDGE_STYLE, SPINE_LEAF_EDGE_STYLE, LEAF_SERVER_EDGE_STYLE


# ── Helpers ──────────────────────────────────────────────────────────────────

def _find_uplink(device, peer_name):
    """Return the uplink dict for the given peer name, or None if not found."""
    for uplink in device.get("uplinks", []):
        if uplink["peer"] == peer_name:
            return uplink
    return None


def _uplink_label(uplink):
    return f"{uplink['local_iface']} ↔ {uplink['peer_iface']}\n{uplink['subnet']}"


def _centered_x(canvas_cx, total_width):
    return canvas_cx - total_width // 2


# ── Overview page ─────────────────────────────────────────────────────────────

def build_overview_page(file, superspine_data, as_groups, show_superspines, layout):
    L = layout

    page = drawpyo.Page(file=file, name="Overview")
    page.width, page.height = L["canvas_width"], L["canvas_height"]

    num_pods    = len(as_groups)
    total_pod_w = num_pods * L["pod_width"] + (num_pods - 1) * L["pod_gap"]
    pod_start_x = L["canvas_padding"] + (L["canvas_width"] - 2 * L["canvas_padding"] - total_pod_w) // 2
    pod_y       = L["pod_y"] if show_superspines else L["ss_y"]
    spine_y     = pod_y + L["pod_top_padding"]
    leaf_y      = spine_y + L["spine_height"] + L["leaf_top_margin"]

    def pod_x(pod_idx): return pod_start_x + pod_idx * (L["pod_width"] + L["pod_gap"])

    ss1 = ss2 = None
    if show_superspines:
        ss_total_w = 2 * L["ss_width"] + L["ss_gap"]
        ss_start_x = L["canvas_padding"] + (L["canvas_width"] - 2 * L["canvas_padding"] - ss_total_w) // 2
        ss1 = make_ss(page, superspine_data[0], pos=(ss_start_x, L["ss_y"]), size=(L["ss_width"], L["ss_height"]))
        ss2 = make_ss(page, superspine_data[1], pos=(ss_start_x + L["ss_width"] + L["ss_gap"], L["ss_y"]), size=(L["ss_width"], L["ss_height"]))

    # Pod regions drawn first so they sit behind spines and leaves
    for pod_idx, group in enumerate(as_groups):
        make_pod_region(page, group, pos=(pod_x(pod_idx), pod_y), size=(L["pod_width"], L["pod_height"]))

    for pod_idx, group in enumerate(as_groups):
        spine_objs = _place_spines_overview(page, group, pod_x(pod_idx), spine_y, L, ss1, ss2, show_superspines)
        _place_leaves_overview(page, group, pod_x(pod_idx), leaf_y, spine_objs, L)


def _place_spines_overview(page, group, pod_left_x, spine_y, L, ss1, ss2, show_superspines):
    total_spine_w = 2 * L["spine_width"] + L["pod_gap"]
    spine_start_x = pod_left_x + (L["pod_width"] - total_spine_w) // 2
    spine_size    = (L["spine_width"], L["spine_height"])

    spine_objs = []
    for spine_idx, spine in enumerate(group["spines"]):
        spine_x = spine_start_x + spine_idx * (L["spine_width"] + L["pod_gap"])
        spine_obj = make_spine(page, spine, group, pos=(spine_x, spine_y), size=spine_size)
        spine_objs.append(spine_obj)
        if show_superspines:
            make_edge(page, ss1, spine_obj, SS1_EDGE_STYLE)
            make_edge(page, ss2, spine_obj, SS2_EDGE_STYLE)

    return spine_objs


def _place_leaves_overview(page, group, pod_left_x, leaf_y, spine_objs, L):
    total_leaf_w = 2 * L["leaf_width"] + L["leaf_gap"]
    leaf_start_x = pod_left_x + (L["pod_width"] - total_leaf_w) // 2
    leaf_size    = (L["leaf_width"], L["leaf_height"])

    for leaf_idx, leaf in enumerate(group["leaves"]):
        leaf_x   = leaf_start_x + leaf_idx * (L["leaf_width"] + L["leaf_gap"])
        leaf_obj = make_leaf(page, leaf, group, pos=(leaf_x, leaf_y), size=leaf_size)
        for spine_obj in spine_objs:
            make_edge(page, spine_obj, leaf_obj, SPINE_LEAF_EDGE_STYLE)


# ── AS detail pages ───────────────────────────────────────────────────────────

def build_as_detail_page(file, group, superspine_data, show_superspines, layout):
    L = layout

    canvas_h = L["canvas_height"] if show_superspines else L["canvas_height_no_ss"]
    spine_y  = L["spine_y"]       if show_superspines else L["spine_y_no_ss"]
    leaf_y   = L["leaf_y"]        if show_superspines else L["leaf_y_no_ss"]
    server_y = L["server_y"]      if show_superspines else L["server_y_no_ss"]
    canvas_cx = L["canvas_width"] // 2

    page = drawpyo.Page(file=file, name=group["asn"])
    page.width, page.height = L["canvas_width"], canvas_h

    ss1 = ss2 = None
    if show_superspines:
        ss_size = (L["ss_width"], L["ss_height"])
        ss1 = make_ss(page, superspine_data[0], pos=(canvas_cx - L["ss_spread"] - L["ss_width"] // 2, L["ss_y"]), size=ss_size)
        ss2 = make_ss(page, superspine_data[1], pos=(canvas_cx + L["ss_spread"] - L["ss_width"] // 2, L["ss_y"]), size=ss_size)

    spine_objs = _place_spines_detail(page, group, canvas_cx, spine_y, superspine_data, ss1, ss2, show_superspines, L)
    leaf_objs  = _place_leaves_detail(page, group, canvas_cx, leaf_y, spine_objs, group["spines"], L)
    _place_servers_detail(page, group, canvas_cx, server_y, leaf_objs, L)


def _place_spines_detail(page, group, canvas_cx, spine_y, superspine_data, ss1, ss2, show_superspines, L):
    total_spine_w = 2 * L["spine_width"] + L["spine_gap"]
    spine_start_x = _centered_x(canvas_cx, total_spine_w)
    spine_size    = (L["spine_width"], L["spine_height"])

    spine_objs = []
    for spine_idx, spine in enumerate(group["spines"]):
        spine_x   = spine_start_x + spine_idx * (L["spine_width"] + L["spine_gap"])
        spine_obj = make_spine(page, spine, group, pos=(spine_x, spine_y), size=spine_size)
        spine_objs.append(spine_obj)

        if show_superspines:
            for ss_device, ss_obj, edge_style in [(superspine_data[0], ss1, SS1_EDGE_STYLE),
                                                   (superspine_data[1], ss2, SS2_EDGE_STYLE)]:
                uplink = _find_uplink(spine, ss_device["name"])
                label  = _uplink_label(uplink) if uplink else ""
                make_edge(page, ss_obj, spine_obj, edge_style, label)

    return spine_objs


def _place_leaves_detail(page, group, canvas_cx, leaf_y, spine_objs, spines, L):
    total_leaf_w = 2 * L["leaf_width"] + L["leaf_gap"]
    leaf_start_x = _centered_x(canvas_cx, total_leaf_w)
    leaf_size    = (L["leaf_width"], L["leaf_height"])

    leaf_objs = []
    for leaf_idx, leaf in enumerate(group["leaves"]):
        leaf_x   = leaf_start_x + leaf_idx * (L["leaf_width"] + L["leaf_gap"])
        leaf_obj = make_leaf(page, leaf, group, pos=(leaf_x, leaf_y), size=leaf_size)
        leaf_objs.append(leaf_obj)

        for spine, spine_obj in zip(spines, spine_objs):
            uplink = _find_uplink(leaf, spine["name"])
            label  = _uplink_label(uplink) if uplink else ""
            make_edge(page, spine_obj, leaf_obj, SPINE_LEAF_EDGE_STYLE, label)

    return leaf_objs


def _place_servers_detail(page, group, canvas_cx, server_y, leaf_objs, L):
    server_w   = L["server_width"]
    server_h   = L["server_height"]
    server_gap = L["server_gap"]
    group_gap  = server_gap * 3

    leaves = group["leaves"]

    # Compute the total width of all server groups so the block can be centered
    group_widths = [len(leaf["servers"]) * server_w + (len(leaf["servers"]) - 1) * server_gap for leaf in leaves]
    total_w = sum(group_widths) + (len(leaves) - 1) * group_gap
    x = _centered_x(canvas_cx, total_w)

    for leaf_idx, (leaf, leaf_obj) in enumerate(zip(leaves, leaf_objs)):
        if leaf_idx > 0:
            x += group_gap
        for server in leaf["servers"]:
            server_obj = make_server(page, server, pos=(x, server_y), size=(server_w, server_h))
            label = f"{server['local_iface']} ↔ {server['peer_iface']}\n{server['ip']}"
            make_edge(page, leaf_obj, server_obj, LEAF_SERVER_EDGE_STYLE, label)
            x += server_w + server_gap
        x -= server_gap  # remove trailing gap after last server in group
