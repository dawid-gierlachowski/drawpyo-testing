_CISCO_BASE = "sketch=0;html=1;pointerEvents=1;dashed=0;strokeColor=#ffffff;strokeWidth=2;verticalLabelPosition=bottom;verticalAlign=top;align=center;outlineConnect=0;fillColor=#036897;"

SS_STYLE    = f"shape=mxgraph.cisco.routers.router;{_CISCO_BASE}"
SPINE_STYLE = f"shape=mxgraph.cisco.switches.layer_3_switch;{_CISCO_BASE}"
LEAF_STYLE  = f"shape=mxgraph.cisco.switches.workgroup_switch;{_CISCO_BASE}"
SERVER_STYLE = f"shape=mxgraph.cisco.servers.standard_server;{_CISCO_BASE}"

POD_STYLE = (
    "rounded=1;dashed=1;dashPattern=6 4;fillColor=none;"
    "strokeColor=#999999;fontSize=11;fontStyle=1;verticalAlign=top;"
)

# Per-pod background fill colours — spines/leaves share the Cisco icon style,
# so the pod region is the only place pod membership is colour-coded
POD_COLORS = ["#dae8fc", "#d5e8d4", "#ffe6cc", "#e1d5e7"]

SS1_EDGE_STYLE         = "endArrow=none;startArrow=none;strokeWidth=1.5;dashed=1;strokeColor=#1e4d78;"
SS2_EDGE_STYLE         = "endArrow=none;startArrow=none;strokeWidth=1.5;dashed=1;strokeColor=#00897b;"
SPINE_LEAF_EDGE_STYLE  = "endArrow=none;startArrow=none;strokeWidth=1.5;strokeColor=#555555;"
LEAF_SERVER_EDGE_STYLE = "endArrow=none;startArrow=none;strokeWidth=1;strokeColor=#999999;"
