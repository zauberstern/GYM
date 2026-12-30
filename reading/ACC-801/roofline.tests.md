# Roofline: An Insightful Visual Performance Model for Multicore Architectures: Test Forms

`ACC-801` · [assignment sheets](roofline.md) · [answer key](roofline.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: The roofline model: operational intensity, the two roofs and the ceilings under them

`ACC-801/roofline/u01`

**Form A**

- **a1.** A device has a peak of 6000 GFLOP/s and a memory bandwidth of 480 GB/s. Per element, a kernel reads two 4-byte inputs, writes one 4-byte output and performs 9 operations. It is measured at 306 GFLOP/s. Give the operational intensity, the intensity at which the two roofs meet, the bound, the share of the bound reached and the achieved bandwidth.
- **a2.** A report says a kernel with an operational intensity of 0.5 operations per byte reached 700 GFLOP/s on a device with 1000 GB/s of memory bandwidth and a peak of 12000 GFLOP/s. Is the claim consistent with the roofline? Name two things in the measurement that you would check.

**Form B**

- **b1.** A device has a peak of 9000 GFLOP/s and a memory bandwidth of 600 GB/s. Per element, a kernel reads one 8-byte value, writes one 8-byte value and performs 4 operations. It is measured at 120 GFLOP/s. Give the operational intensity, the intensity at which the two roofs meet, the bound, the share of the bound reached and the achieved bandwidth.
- **b2.** A report says a kernel with an operational intensity of 2 operations per byte reached 700 GFLOP/s on a device with 400 GB/s of memory bandwidth and a peak of 5000 GFLOP/s, and that doubling the threads per block will double the throughput. Is the measured figure consistent with the roofline, and can the prediction hold?

**Explain (both forms).** Explain how to build a roofline for one device and how to place a measured kernel on it so that a reader can check the figure.
