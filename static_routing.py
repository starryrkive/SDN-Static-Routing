from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()


def install_rule(connection, in_port, out_port):
    """
    Helper function to install a flow rule
    """
    msg = of.ofp_flow_mod()
    msg.match.in_port = in_port
    msg.actions.append(of.ofp_action_output(port=out_port))
    connection.send(msg)


def _handle_ConnectionUp(event):
    dpid = event.dpid
    log.info("Switch %s connected", dpid)

    # -------- SWITCH s1 --------
    # h1 <-> s2 (forward traffic towards s2 only, NOT s3)
    if dpid == 1:
        # from h1 → s2
        install_rule(event.connection, in_port=1, out_port=2)

        # from s2 → h1
        install_rule(event.connection, in_port=2, out_port=1)

        log.info("Installed rules on s1 (forcing path to s2, ignoring s3)")

    # -------- SWITCH s2 --------
    # s1 <-> h2
    elif dpid == 2:
        # from s1 → h2
        install_rule(event.connection, in_port=1, out_port=2)

        # from h2 → s1
        install_rule(event.connection, in_port=2, out_port=1)

        log.info("Installed rules on s2 (connecting h1 to h2)")

    # -------- SWITCH s3 --------
    # intentionally unused
    elif dpid == 3:
        log.info("Switch s3 connected but no rules installed (unused path)")


def launch():
    """
    Starts the controller
    """
    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)
