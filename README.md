# SDN Static Routing using POX Controller

## 1. Problem Statement

This project demonstrates static routing using Software Defined Networking (SDN). A centralized controller (POX) installs predefined flow rules in OpenFlow switches to enforce a fixed routing path between hosts, instead of relying on dynamic learning.

## 2. Objective

* To implement controller-based routing using SDN principles
* To design and apply match–action flow rules
* To analyze network behavior in a multi-switch topology

## 3. Tools and Technologies

* Mininet (network simulation)
* POX Controller
* OpenFlow Protocol
* iperf (throughput measurement)

## 4. Network Topology

h1 ---- s1 ---- s2 ---- h2
|
s3

* h1 and h2 are hosts
* s1, s2, and s3 are OpenFlow switches
* An alternate path exists via s3
* The controller enforces routing through s1 → s2 only

## 5. Implementation Details

The POX controller installs static flow rules when switches connect:

* On s1:

  * Traffic from h1 is forwarded to s2
  * Traffic from s2 is forwarded to h1

* On s2:

  * Traffic from s1 is forwarded to h2
  * Traffic from h2 is forwarded to s1

* On s3:

  * No flow rules are installed, making it an unused path

This ensures that all packets follow a predefined route (s1 → s2), even though an alternative path is available.

## 6. Execution Steps

### Start Controller

cd pox
python3 pox.py log.level --DEBUG static_routing

### Run Mininet

sudo mn --custom topo.py --topo mytopo --controller=remote

## 7. Results

### Ping Test

All hosts successfully communicated with 0% packet loss, confirming correct connectivity.

### Flow Table Verification

Flow tables were inspected using:
dpctl dump-flows

The output confirms that static match–action rules are installed on s1 and s2.

### Throughput Measurement

Using iperf, high bandwidth was observed, demonstrating efficient packet forwarding under static routing.

## 8. Validation and Regression Testing

After restarting the controller and Mininet, the same flow rules were reinstalled automatically. The routing behavior remained consistent, confirming correctness and stability.

## 9. Proof of Execution

Screenshots are provided in the `screenshots/` directory:

* ping.png
* flows.png
* controller.png
* iperf.png

## 10. Conclusion

This project successfully demonstrates static routing using SDN in a multi-switch environment. The controller enforces a fixed routing path using explicit flow rules, ensuring predictable and stable network behavior while avoiding alternate routes.
