// File: tb/tb_digital_controller.v
`timescale 1ns/1ps
module tb_digital_controller;
    reg reset, enable, input_a, input_b;
    wire output_y;
    reg expected;
    integer r, e, a, b;
    integer tests, errors;

    digital_controller dut (
        .reset(reset), .enable(enable),
        .input_a(input_a), .input_b(input_b),
        .output_y(output_y)
    );

    initial begin
        tests = 0; errors = 0;
        for (r = 0; r <= 1; r = r + 1) begin
            for (e = 0; e <= 1; e = e + 1) begin
                for (a = 0; a <= 1; a = a + 1) begin
                    for (b = 0; b <= 1; b = b + 1) begin
                        reset = r; enable = e; input_a = a; input_b = b;
                        expected = (~r) & e & a & b;
                        #1;
                        tests = tests + 1;
                        if (output_y !== expected) begin
                            errors = errors + 1;
                            $display("FAIL reset=%0d enable=%0d a=%0d b=%0d expected=%0d observed=%b",
                                     r, e, a, b, expected, output_y);
                        end else begin
                            $display("PASS reset=%0d enable=%0d a=%0d b=%0d expected=%0d observed=%b",
                                     r, e, a, b, expected, output_y);
                        end
                    end
                end
            end
        end
        $display("SUMMARY tests=%0d errors=%0d", tests, errors);
        if (errors != 0) $fatal(1, "One or more tests failed");
        $finish;
    end
endmodule
