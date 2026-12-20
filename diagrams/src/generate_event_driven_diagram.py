"""
Generate diagram: Event-Driven Architecture.
Requires: pip install diagrams  |  Graphviz installed on PATH.
"""
import os
import sys

_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _root]
if "" in sys.path:
    sys.path.remove("")
gv = r"C:\Program Files\Graphviz\bin"
if os.path.isdir(gv) and gv not in os.environ.get("PATH", ""):
    os.environ["PATH"] = gv + os.pathsep + os.environ.get("PATH", "")

from diagrams.aws.compute import Lambda
from diagrams.aws.integration import SNS, SQS, Eventbridge

from diagrams import Cluster, Diagram, Edge

graph_attr = {"fontsize": "13", "bgcolor": "white", "pad": "0.8", "splines": "spline", "nodesep": "0.7", "ranksep": "0.9"}

out = os.path.join(os.path.dirname(__file__), "..", "output", "event_driven_architecture")

with Diagram(
    "Event-Driven Architecture",
    filename=out,
    outformat="png",
    show=False,
    direction="LR",
    graph_attr=graph_attr,
):
    producer = Lambda("Producer")

    with Cluster("Event Bus"):
        bus = Eventbridge("EventBridge")
        topic = SNS("SNS Topic")

    with Cluster("Consumers"):
        c1 = Lambda("Consumer A")
        c2 = Lambda("Consumer B")
        c3 = Lambda("Consumer C")

    dlq = SQS("DLQ")

    producer >> Edge(label="event") >> bus
    bus >> topic
    topic >> c1
    topic >> c2
    topic >> c3
    c2 >> Edge(label="fail") >> dlq

print("Diagram saved as event_driven_architecture.png")
