# pipewire · riscv64 · Record some test commands, actual outputs and results

**Installed tests** · With `-Dinstalled_tests=enabled`, PipeWire installs the test programs, benchmarks, examples and test descriptors.

| Arch | `%bcond tests` | Entries | Passed | Skipped | Failed | Blocked |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 59 | 22 | 0 | 1 | 36 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 59 | 22 | 0 | 1 | 36 |

The AEC benchmark failed because the build disables WebRTC echo cancellation. On each architecture, 35 tests required a configured PipeWire graph and a media peer. The ALSA stress test lacked an isolated capture environment on x86_64 and an ALSA device on riscv64.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<a id="on-1"></a>

## 1. benchmark-fmt-ops.test · PASS

Measure audio sample format conversion speed.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops
```

<details>
<summary>Command output · exit 0</summary>

```text
200000000    	test_16_to_16d                   c 	 samples 0, channels 1
218340611    	test_16_to_16d                   c 	 samples 0, channels 2
218340611    	test_16_to_16d                   c 	 samples 0, channels 4
218340611    	test_16_to_16d                   c 	 samples 0, channels 6
217864923    	test_16_to_16d                   c 	 samples 0, channels 8
218340611    	test_16_to_16d                   c 	 samples 0, channels 11
141043723    	test_16_to_16d                   c 	 samples 1, channels 1
114285714    	test_16_to_16d                   c 	 samples 1, channels 2
104275286    	test_16_to_16d                   c 	 samples 1, channels 4
85689802     	test_16_to_16d                   c 	 samples 1, channels 6
80000000     	test_16_to_16d                   c 	 samples 1, channels 8
64850843     	test_16_to_16d                   c 	 samples 1, channels 11
4301260      	test_16_to_16d                   c 	 samples 12, channels 11
3791612      	test_16_to_16d                   c 	 samples 16, channels 8
5357334      	test_16_to_16d                   c 	 samples 22, channels 6
4152479      	test_16_to_16d                   c 	 samples 32, channels 4
944929       	test_16_to_16d                   c 	 samples 47, channels 11
3328894      	test_16_to_16d                   c 	 samples 64, channels 2
931367       	test_16_to_16d                   c 	 samples 65, channels 8
1514279      	test_16_to_16d                   c 	 samples 86, channels 6
4624491      	test_16_to_16d                   c 	 samples 128, channels 1
1167378      	test_16_to_16d                   c 	 samples 129, channels 4
850202       	test_16_to_16d                   c 	 samples 257, channels 2
116330       	test_16_to_16d                   c 	 samples 373, channels 11
117051       	test_16_to_16d                   c 	 samples 512, channels 8
1211577      	test_16_to_16d                   c 	 samples 513, channels 1
148056       	test_16_to_16d                   c 	 samples 683, channels 6
135931       	test_16_to_16d                   c 	 samples 1024, channels 4
107297       	test_16_to_16d                   c 	 samples 2048, channels 2
153973       	test_16_to_16d                   c 	 samples 4096, channels 1
240384615    	test_16d_to_16                   c 	 samples 0, channels 1
239808153    	test_16d_to_16                   c 	 samples 0, channels 2
239808153    	test_16d_to_16                   c 	 samples 0, channels 4
266666666    	test_16d_to_16                   c 	 samples 0, channels 6
266666666    	test_16d_to_16                   c 	 samples 0, channels 8
266666666    	test_16d_to_16                   c 	 samples 0, channels 11
171232876    	test_16d_to_16                   c 	 samples 1, channels 1
114285714    	test_16d_to_16                   c 	 samples 1, channels 2
88888888     	test_16d_to_16                   c 	 samples 1, channels 4
80000000     	test_16d_to_16                   c 	 samples 1, channels 6
63131313     	test_16d_to_16                   c 	 samples 1, channels 8
54555373     	test_16d_to_16                   c 	 samples 1, channels 11
5970505      	test_16d_to_16                   c 	 samples 12, channels 11
5700929      	test_16d_to_16                   c 	 samples 16, channels 8
4848719      	test_16d_to_16                   c 	 samples 22, channels 6
4387889      	test_16d_to_16                   c 	 samples 32, channels 4
1645061      	test_16d_to_16                   c 	 samples 47, channels 11
3333444      	test_16d_to_16                   c 	 samples 64, channels 2
1511418      	test_16d_to_16                   c 	 samples 65, channels 8
1401954      	test_16d_to_16                   c 	 samples 86, channels 6
4660483      	test_16d_to_16                   c 	 samples 128, channels 1
1127878      	test_16d_to_16                   c 	 samples 129, channels 4
849307       	test_16d_to_16                   c 	 samples 257, channels 2
206926       	test_16d_to_16                   c 	 samples 373, channels 11
65196        	test_16d_to_16                   c 	 samples 512, channels 8
1235910      	test_16d_to_16                   c 	 samples 513, channels 1
139445       	test_16d_to_16                   c 	 samples 683, channels 6
33528        	test_16d_to_16                   c 	 samples 1024, channels 4
106356       	test_16d_to_16                   c 	 samples 2048, channels 2
155298       	test_16d_to_16                   c 	 samples 4096, channels 1
239808153    	test_24_to_24d                   c 	 samples 0, channels 1
266666666    	test_24_to_24d                   c 	 samples 0, channels 2
266666666    	test_24_to_24d                   c 	 samples 0, channels 4
266666666    	test_24_to_24d                   c 	 samples 0, channels 6
300300300    	test_24_to_24d                   c 	 samples 0, channels 8
299401197    	test_24_to_24d                   c 	 samples 0, channels 11
160000000    	test_24_to_24d                   c 	 samples 1, channels 1
109051254    	test_24_to_24d                   c 	 samples 1, channels 2
100000000    	test_24_to_24d                   c 	 samples 1, channels 4
80000000     	test_24_to_24d                   c 	 samples 1, channels 6
64892926     	test_24_to_24d                   c 	 samples 1, channels 8
47080979     	test_24_to_24d                   c 	 samples 1, channels 11
3864883      	test_24_to_24d                   c 	 samples 12, channels 11
3361570      	test_24_to_24d                   c 	 samples 16, channels 8
3941042      	test_24_to_24d                   c 	 samples 22, channels 6
3993610      	test_24_to_24d                   c 	 samples 32, channels 4
833958       	test_24_to_24d                   c 	 samples 47, channels 11
3204409      	test_24_to_24d                   c 	 samples 64, channels 2
840972       	test_24_to_24d                   c 	 samples 65, channels 8
1010580      	test_24_to_24d                   c 	 samples 86, channels 6
4047435      	test_24_to_24d                   c 	 samples 128, channels 1
1100473      	test_24_to_24d                   c 	 samples 129, channels 4
849307       	test_24_to_24d                   c 	 samples 257, channels 2
104901       	test_24_to_24d                   c 	 samples 373, channels 11
106304       	test_24_to_24d                   c 	 samples 512, channels 8
1056401      	test_24_to_24d                   c 	 samples 513, channels 1
126803       	test_24_to_24d                   c 	 samples 683, channels 6
106276       	test_24_to_24d                   c 	 samples 1024, channels 4
105746       	test_24_to_24d                   c 	 samples 2048, channels 2
133526       	test_24_to_24d                   c 	 samples 4096, channels 1
150150150    	test_24d_to_24                   c 	 samples 0, channels 1
149925037    	test_24d_to_24                   c 	 samples 0, channels 2
149925037    	test_24d_to_24                   c 	 samples 0, channels 4
149925037    	test_24d_to_24                   c 	 samples 0, channels 6
160000000    	test_24d_to_24                   c 	 samples 0, channels 8
160000000    	test_24d_to_24                   c 	 samples 0, channels 11
109051254    	test_24d_to_24                   c 	 samples 1, channels 1
80000000     	test_24d_to_24                   c 	 samples 1, channels 2
72727272     	test_24d_to_24                   c 	 samples 1, channels 4
58548009     	test_24d_to_24                   c 	 samples 1, channels 6
51072522     	test_24d_to_24                   c 	 samples 1, channels 8
42105263     	test_24d_to_24                   c 	 samples 1, channels 11
4800307      	test_24d_to_24                   c 	 samples 12, channels 11
4790648      	test_24d_to_24                   c 	 samples 16, channels 8
4494584      	test_24d_to_24                   c 	 samples 22, channels 6
4109814      	test_24d_to_24                   c 	 samples 32, channels 4
1280065      	test_24d_to_24                   c 	 samples 47, channels 11
2572479      	test_24d_to_24                   c 	 samples 64, channels 2
1235910      	test_24d_to_24                   c 	 samples 65, channels 8
1201273      	test_24d_to_24                   c 	 samples 86, channels 6
4040567      	test_24d_to_24                   c 	 samples 128, channels 1
1049923      	test_24d_to_24                   c 	 samples 129, channels 4
654703       	test_24d_to_24                   c 	 samples 257, channels 2
131384       	test_24d_to_24                   c 	 samples 373, channels 11
26687        	test_24d_to_24                   c 	 samples 512, channels 8
1055943      	test_24d_to_24                   c 	 samples 513, channels 1
66300        	test_24d_to_24                   c 	 samples 683, channels 6
23078        	test_24d_to_24                   c 	 samples 1024, channels 4
38193        	test_24d_to_24                   c 	 samples 2048, channels 2
132531       	test_24d_to_24                   c 	 samples 4096, channels 1
217864923    	test_32_to_32d                   c 	 samples 0, channels 1
218340611    	test_32_to_32d                   c 	 samples 0, channels 2
240384615    	test_32_to_32d                   c 	 samples 0, channels 4
240384615    	test_32_to_32d                   c 	 samples 0, channels 6
239808153    	test_32_to_32d                   c 	 samples 0, channels 8
266666666    	test_32_to_32d                   c 	 samples 0, channels 11
160000000    	test_32_to_32d                   c 	 samples 1, channels 1
109051254    	test_32_to_32d                   c 	 samples 1, channels 2
92336103     	test_32_to_32d                   c 	 samples 1, channels 4
74962518     	test_32_to_32d                   c 	 samples 1, channels 6
63171193     	test_32_to_32d                   c 	 samples 1, channels 8
57175528     	test_32_to_32d                   c 	 samples 1, channels 11
6107243      	test_32_to_32d                   c 	 samples 12, channels 11
5926277      	test_32_to_32d                   c 	 samples 16, channels 8
5042355      	test_32_to_32d                   c 	 samples 22, channels 6
4403928      	test_32_to_32d                   c 	 samples 32, channels 4
1640554      	test_32_to_32d                   c 	 samples 47, channels 11
3433712      	test_32_to_32d                   c 	 samples 64, channels 2
1513340      	test_32_to_32d                   c 	 samples 65, channels 8
1330459      	test_32_to_32d                   c 	 samples 86, channels 6
4706103      	test_32_to_32d                   c 	 samples 128, channels 1
1125239      	test_32_to_32d                   c 	 samples 129, channels 4
892578       	test_32_to_32d                   c 	 samples 257, channels 2
197363       	test_32_to_32d                   c 	 samples 373, channels 11
193903       	test_32_to_32d                   c 	 samples 512, channels 8
1231466      	test_32_to_32d                   c 	 samples 513, channels 1
169083       	test_32_to_32d                   c 	 samples 683, channels 6
142950       	test_32_to_32d                   c 	 samples 1024, channels 4
112255       	test_32_to_32d                   c 	 samples 2048, channels 2
155580       	test_32_to_32d                   c 	 samples 4096, channels 1
239808153    	test_32d_to_32                   c 	 samples 0, channels 1
266666666    	test_32d_to_32                   c 	 samples 0, channels 2
266666666    	test_32d_to_32                   c 	 samples 0, channels 4
266666666    	test_32d_to_32                   c 	 samples 0, channels 6
266666666    	test_32d_to_32                   c 	 samples 0, channels 8
266666666    	test_32d_to_32                   c 	 samples 0, channels 11
171526586    	test_32d_to_32                   c 	 samples 1, channels 1
114285714    	test_32d_to_32                   c 	 samples 1, channels 2
92336103     	test_32d_to_32                   c 	 samples 1, channels 4
77459333     	test_32d_to_32                   c 	 samples 1, channels 6
70571630     	test_32d_to_32                   c 	 samples 1, channels 8
58513750     	test_32d_to_32                   c 	 samples 1, channels 11
6122573      	test_32d_to_32                   c 	 samples 12, channels 11
5492393      	test_32d_to_32                   c 	 samples 16, channels 8
5053057      	test_32d_to_32                   c 	 samples 22, channels 6
4706103      	test_32d_to_32                   c 	 samples 32, channels 4
1648451      	test_32d_to_32                   c 	 samples 47, channels 11
3347392      	test_32d_to_32                   c 	 samples 64, channels 2
1397878      	test_32d_to_32                   c 	 samples 65, channels 8
1334151      	test_32d_to_32                   c 	 samples 86, channels 6
4706103      	test_32d_to_32                   c 	 samples 128, channels 1
1206098      	test_32d_to_32                   c 	 samples 129, channels 4
849610       	test_32d_to_32                   c 	 samples 257, channels 2
207212       	test_32d_to_32                   c 	 samples 373, channels 11
63547        	test_32d_to_32                   c 	 samples 512, channels 8
1229573      	test_32d_to_32                   c 	 samples 513, channels 1
128514       	test_32d_to_32                   c 	 samples 683, channels 6
36185        	test_32d_to_32                   c 	 samples 1024, channels 4
105742       	test_32d_to_32                   c 	 samples 2048, channels 2
157200       	test_32d_to_32                   c 	 samples 4096, channels 1
239808153    	test_8_to_8d                     c 	 samples 0, channels 1
266666666    	test_8_to_8d                     c 	 samples 0, channels 2
266666666    	test_8_to_8d                     c 	 samples 0, channels 4
266666666    	test_8_to_8d                     c 	 samples 0, channels 6
266666666    	test_8_to_8d                     c 	 samples 0, channels 8
266666666    	test_8_to_8d                     c 	 samples 0, channels 11
171526586    	test_8_to_8d                     c 	 samples 1, channels 1
96061479     	test_8_to_8d                     c 	 samples 1, channels 2
100000000    	test_8_to_8d                     c 	 samples 1, channels 4
77399380     	test_8_to_8d                     c 	 samples 1, channels 6
66666666     	test_8_to_8d                     c 	 samples 1, channels 8
57142857     	test_8_to_8d                     c 	 samples 1, channels 11
4379817      	test_8_to_8d                     c 	 samples 12, channels 11
3785584      	test_8_to_8d                     c 	 samples 16, channels 8
5106730      	test_8_to_8d                     c 	 samples 22, channels 6
3566333      	test_8_to_8d                     c 	 samples 32, channels 4
942711       	test_8_to_8d                     c 	 samples 47, channels 11
3571556      	test_8_to_8d                     c 	 samples 64, channels 2
936461       	test_8_to_8d                     c 	 samples 65, channels 8
1232103      	test_8_to_8d                     c 	 samples 86, channels 6
4669406      	test_8_to_8d                     c 	 samples 128, channels 1
1055464      	test_8_to_8d                     c 	 samples 129, channels 4
919946       	test_8_to_8d                     c 	 samples 257, channels 2
117475       	test_8_to_8d                     c 	 samples 373, channels 11
119024       	test_8_to_8d                     c 	 samples 512, channels 8
1210976      	test_8_to_8d                     c 	 samples 513, channels 1
132049       	test_8_to_8d                     c 	 samples 683, channels 6
115747       	test_8_to_8d                     c 	 samples 1024, channels 4
117400       	test_8_to_8d                     c 	 samples 2048, channels 2
153786       	test_8_to_8d                     c 	 samples 4096, channels 1
114285714    	test_8d_to_8                     c 	 samples 0, channels 1
200000000    	test_8d_to_8                     c 	 samples 0, channels 2
217864923    	test_8d_to_8                     c 	 samples 0, channels 4
200000000    	test_8d_to_8                     c 	 samples 0, channels 6
218340611    	test_8d_to_8                     c 	 samples 0, channels 8
218340611    	test_8d_to_8                     c 	 samples 0, channels 11
141242937    	test_8d_to_8                     c 	 samples 1, channels 1
104384133    	test_8d_to_8                     c 	 samples 1, channels 2
95969289     	test_8d_to_8                     c 	 samples 1, channels 4
80000000     	test_8d_to_8                     c 	 samples 1, channels 6
68587105     	test_8d_to_8                     c 	 samples 1, channels 8
58548009     	test_8d_to_8                     c 	 samples 1, channels 11
6539794      	test_8d_to_8                     c 	 samples 12, channels 11
6383657      	test_8d_to_8                     c 	 samples 16, channels 8
5854115      	test_8d_to_8                     c 	 samples 22, channels 6
4969191      	test_8d_to_8                     c 	 samples 32, channels 4
1767408      	test_8d_to_8                     c 	 samples 47, channels 11
3306003      	test_8d_to_8                     c 	 samples 64, channels 2
1662151      	test_8d_to_8                     c 	 samples 65, channels 8
1572821      	test_8d_to_8                     c 	 samples 86, channels 6
4095842      	test_8d_to_8                     c 	 samples 128, channels 1
1283499      	test_8d_to_8                     c 	 samples 129, channels 4
848399       	test_8d_to_8                     c 	 samples 257, channels 2
221557       	test_8d_to_8                     c 	 samples 373, channels 11
68524        	test_8d_to_8                     c 	 samples 512, channels 8
1059658      	test_8d_to_8                     c 	 samples 513, channels 1
144057       	test_8d_to_8                     c 	 samples 683, channels 6
30979        	test_8d_to_8                     c 	 samples 1024, channels 4
106881       	test_8d_to_8                     c 	 samples 2048, channels 2
132809       	test_8d_to_8                     c 	 samples 4096, channels 1
160000000    	test_f32_s16                     rvv 	 samples 0, channels 1
133333333    	test_f32_s16                     c 	 samples 0, channels 1
200000000    	test_f32_s16                     c 	 samples 0, channels 2
171526586    	test_f32_s16                     rvv 	 samples 0, channels 2
200000000    	test_f32_s16                     c 	 samples 0, channels 4
171526586    	test_f32_s16                     rvv 	 samples 0, channels 4
200000000    	test_f32_s16                     c 	 samples 0, channels 6
171232876    	test_f32_s16                     rvv 	 samples 0, channels 6
200000000    	test_f32_s16                     c 	 samples 0, channels 8
184501845    	test_f32_s16                     rvv 	 samples 0, channels 8
217864923    	test_f32_s16                     c 	 samples 0, channels 11
184501845    	test_f32_s16                     rvv 	 samples 0, channels 11
96061479     	test_f32_s16                     c 	 samples 1, channels 1
95969289     	test_f32_s16                     rvv 	 samples 1, channels 1
109051254    	test_f32_s16                     rvv 	 samples 1, channels 2
82781456     	test_f32_s16                     c 	 samples 1, channels 2
72727272     	test_f32_s16                     c 	 samples 1, channels 4
70621468     	test_f32_s16                     rvv 	 samples 1, channels 4
55834729     	test_f32_s16                     rvv 	 samples 1, channels 6
38095238     	test_f32_s16                     c 	 samples 1, channels 6
63171193     	test_f32_s16                     rvv 	 samples 1, channels 8
39339103     	test_f32_s16                     c 	 samples 1, channels 8
58548009     	test_f32_s16                     rvv 	 samples 1, channels 11
26378264     	test_f32_s16                     c 	 samples 1, channels 11
20337604     	test_f32_s16                     rvv 	 samples 12, channels 11
2464207      	test_f32_s16                     c 	 samples 12, channels 11
29638411     	test_f32_s16                     rvv 	 samples 16, channels 8
2537169      	test_f32_s16                     c 	 samples 16, channels 8
20341741     	test_f32_s16                     rvv 	 samples 22, channels 6
2461659      	test_f32_s16                     c 	 samples 22, channels 6
30003000     	test_f32_s16                     rvv 	 samples 32, channels 4
2539811      	test_f32_s16                     c 	 samples 32, channels 4
6818956      	test_f32_s16                     rvv 	 samples 47, channels 11
626503       	test_f32_s16                     c 	 samples 47, channels 11
31172069     	test_f32_s16                     rvv 	 samples 64, channels 2
2539811      	test_f32_s16                     c 	 samples 64, channels 2
6818491      	test_f32_s16                     rvv 	 samples 65, channels 8
626338       	test_f32_s16                     c 	 samples 65, channels 8
6897027      	test_f32_s16                     rvv 	 samples 86, channels 6
631448       	test_f32_s16                     c 	 samples 86, channels 6
30385900     	test_f32_s16                     rvv 	 samples 128, channels 1
2534404      	test_f32_s16                     c 	 samples 128, channels 1
6818491      	test_f32_s16                     rvv 	 samples 129, channels 4
631448       	test_f32_s16                     c 	 samples 129, channels 4
6897027      	test_f32_s16                     rvv 	 samples 257, channels 2
602293       	test_f32_s16                     c 	 samples 257, channels 2
852013       	test_f32_s16                     rvv 	 samples 373, channels 11
79053        	test_f32_s16                     c 	 samples 373, channels 11
872463       	test_f32_s16                     rvv 	 samples 512, channels 8
79474        	test_f32_s16                     c 	 samples 512, channels 8
6760868      	test_f32_s16                     rvv 	 samples 513, channels 1
631117       	test_f32_s16                     c 	 samples 513, channels 1
855966       	test_f32_s16                     rvv 	 samples 683, channels 6
79398        	test_f32_s16                     c 	 samples 683, channels 6
872463       	test_f32_s16                     rvv 	 samples 1024, channels 4
79160        	test_f32_s16                     c 	 samples 1024, channels 4
870246       	test_f32_s16                     rvv 	 samples 2048, channels 2
79474        	test_f32_s16                     c 	 samples 2048, channels 2
869300       	test_f32_s16                     rvv 	 samples 4096, channels 1
79474        	test_f32_s16                     c 	 samples 4096, channels 1
266666666    	test_f32_s16d                    c 	 samples 0, channels 1
240384615    	test_f32_s16d                    c 	 samples 0, channels 2
266666666    	test_f32_s16d                    c 	 samples 0, channels 4
266666666    	test_f32_s16d                    c 	 samples 0, channels 6
266666666    	test_f32_s16d                    c 	 samples 0, channels 8
266666666    	test_f32_s16d                    c 	 samples 0, channels 11
133333333    	test_f32_s16d                    c 	 samples 1, channels 1
104275286    	test_f32_s16d                    c 	 samples 1, channels 2
75018754     	test_f32_s16d                    c 	 samples 1, channels 4
61538461     	test_f32_s16d                    c 	 samples 1, channels 6
48007681     	test_f32_s16d                    c 	 samples 1, channels 8
38095238     	test_f32_s16d                    c 	 samples 1, channels 11
3555808      	test_f32_s16d                    c 	 samples 12, channels 11
3614675      	test_f32_s16d                    c 	 samples 16, channels 8
3545219      	test_f32_s16d                    c 	 samples 22, channels 6
3347504      	test_f32_s16d                    c 	 samples 32, channels 4
936820       	test_f32_s16d                    c 	 samples 47, channels 11
2553300      	test_f32_s16d                    c 	 samples 64, channels 2
926337       	test_f32_s16d                    c 	 samples 65, channels 8
950181       	test_f32_s16d                    c 	 samples 86, channels 6
3200204      	test_f32_s16d                    c 	 samples 128, channels 1
884024       	test_f32_s16d                    c 	 samples 129, channels 4
653453       	test_f32_s16d                    c 	 samples 257, channels 2
115786       	test_f32_s16d                    c 	 samples 373, channels 11
116829       	test_f32_s16d                    c 	 samples 512, channels 8
831068       	test_f32_s16d                    c 	 samples 513, channels 1
119510       	test_f32_s16d                    c 	 samples 683, channels 6
111210       	test_f32_s16d                    c 	 samples 1024, channels 4
82507        	test_f32_s16d                    c 	 samples 2048, channels 2
105094       	test_f32_s16d                    c 	 samples 4096, channels 1
141043723    	test_f32_s24                     c 	 samples 0, channels 1
218340611    	test_f32_s24                     c 	 samples 0, channels 2
149925037    	test_f32_s24                     c 	 samples 0, channels 4
171232876    	test_f32_s24                     c 	 samples 0, channels 6
217864923    	test_f32_s24                     c 	 samples 0, channels 8
239808153    	test_f32_s24                     c 	 samples 0, channels 11
119904076    	test_f32_s24                     c 	 samples 1, channels 1
80000000     	test_f32_s24                     c 	 samples 1, channels 2
22431583     	test_f32_s24                     c 	 samples 1, channels 4
16439256     	test_f32_s24                     c 	 samples 1, channels 6
12904890     	test_f32_s24                     c 	 samples 1, channels 8
10435145     	test_f32_s24                     c 	 samples 1, channels 11
856890       	test_f32_s24                     c 	 samples 12, channels 11
884681       	test_f32_s24                     c 	 samples 16, channels 8
858722       	test_f32_s24                     c 	 samples 22, channels 6
882729       	test_f32_s24                     c 	 samples 32, channels 4
220175       	test_f32_s24                     c 	 samples 47, channels 11
884353       	test_f32_s24                     c 	 samples 64, channels 2
218850       	test_f32_s24                     c 	 samples 65, channels 8
220418       	test_f32_s24                     c 	 samples 86, channels 6
833958       	test_f32_s24                     c 	 samples 128, channels 1
220418       	test_f32_s24                     c 	 samples 129, channels 4
221190       	test_f32_s24                     c 	 samples 257, channels 2
27801        	test_f32_s24                     c 	 samples 373, channels 11
27847        	test_f32_s24                     c 	 samples 512, channels 8
221885       	test_f32_s24                     c 	 samples 513, channels 1
27838        	test_f32_s24                     c 	 samples 683, channels 6
27852        	test_f32_s24                     c 	 samples 1024, channels 4
27848        	test_f32_s24                     c 	 samples 2048, channels 2
27848        	test_f32_s24                     c 	 samples 4096, channels 1
160000000    	test_f32_s24_32                  c 	 samples 0, channels 1
240384615    	test_f32_s24_32                  c 	 samples 0, channels 2
239808153    	test_f32_s24_32                  c 	 samples 0, channels 4
240384615    	test_f32_s24_32                  c 	 samples 0, channels 6
240384615    	test_f32_s24_32                  c 	 samples 0, channels 8
240384615    	test_f32_s24_32                  c 	 samples 0, channels 11
133333333    	test_f32_s24_32                  c 	 samples 1, channels 1
92250922     	test_f32_s24_32                  c 	 samples 1, channels 2
82781456     	test_f32_s24_32                  c 	 samples 1, channels 4
42863266     	test_f32_s24_32                  c 	 samples 1, channels 6
44444444     	test_f32_s24_32                  c 	 samples 1, channels 8
29629629     	test_f32_s24_32                  c 	 samples 1, channels 11
2768319      	test_f32_s24_32                  c 	 samples 12, channels 11
2857306      	test_f32_s24_32                  c 	 samples 16, channels 8
2765180      	test_f32_s24_32                  c 	 samples 22, channels 6
2853881      	test_f32_s24_32                  c 	 samples 32, channels 4
704681       	test_f32_s24_32                  c 	 samples 47, channels 11
2857306      	test_f32_s24_32                  c 	 samples 64, channels 2
673627       	test_f32_s24_32                  c 	 samples 65, channels 8
710307       	test_f32_s24_32                  c 	 samples 86, channels 6
2850545      	test_f32_s24_32                  c 	 samples 128, channels 1
710307       	test_f32_s24_32                  c 	 samples 129, channels 4
710313       	test_f32_s24_32                  c 	 samples 257, channels 2
89234        	test_f32_s24_32                  c 	 samples 373, channels 11
89410        	test_f32_s24_32                  c 	 samples 512, channels 8
709889       	test_f32_s24_32                  c 	 samples 513, channels 1
88976        	test_f32_s24_32                  c 	 samples 683, channels 6
89410        	test_f32_s24_32                  c 	 samples 1024, channels 4
89413        	test_f32_s24_32                  c 	 samples 2048, channels 2
89410        	test_f32_s24_32                  c 	 samples 4096, channels 1
160000000    	test_f32_s24_32d                 c 	 samples 0, channels 1
218340611    	test_f32_s24_32d                 c 	 samples 0, channels 2
239808153    	test_f32_s24_32d                 c 	 samples 0, channels 4
240384615    	test_f32_s24_32d                 c 	 samples 0, channels 6
240384615    	test_f32_s24_32d                 c 	 samples 0, channels 8
240384615    	test_f32_s24_32d                 c 	 samples 0, channels 11
126422250    	test_f32_s24_32d                 c 	 samples 1, channels 1
88888888     	test_f32_s24_32d                 c 	 samples 1, channels 2
70571630     	test_f32_s24_32d                 c 	 samples 1, channels 4
57142857     	test_f32_s24_32d                 c 	 samples 1, channels 6
47984644     	test_f32_s24_32d                 c 	 samples 1, channels 8
38095238     	test_f32_s24_32d                 c 	 samples 1, channels 11
3550379      	test_f32_s24_32d                 c 	 samples 12, channels 11
3681207      	test_f32_s24_32d                 c 	 samples 16, channels 8
3598416      	test_f32_s24_32d                 c 	 samples 22, channels 6
3566333      	test_f32_s24_32d                 c 	 samples 32, channels 4
946431       	test_f32_s24_32d                 c 	 samples 47, channels 11
2746121      	test_f32_s24_32d                 c 	 samples 64, channels 2
955849       	test_f32_s24_32d                 c 	 samples 65, channels 8
978454       	test_f32_s24_32d                 c 	 samples 86, channels 6
3183192      	test_f32_s24_32d                 c 	 samples 128, channels 1
928479       	test_f32_s24_32d                 c 	 samples 129, channels 4
706129       	test_f32_s24_32d                 c 	 samples 257, channels 2
121176       	test_f32_s24_32d                 c 	 samples 373, channels 11
121011       	test_f32_s24_32d                 c 	 samples 512, channels 8
830785       	test_f32_s24_32d                 c 	 samples 513, channels 1
120507       	test_f32_s24_32d                 c 	 samples 683, channels 6
117234       	test_f32_s24_32d                 c 	 samples 1024, channels 4
89360        	test_f32_s24_32d                 c 	 samples 2048, channels 2
105523       	test_f32_s24_32d                 c 	 samples 4096, channels 1
239808153    	test_f32_s24d                    c 	 samples 0, channels 1
266666666    	test_f32_s24d                    c 	 samples 0, channels 2
266666666    	test_f32_s24d                    c 	 samples 0, channels 4
266666666    	test_f32_s24d                    c 	 samples 0, channels 6
266666666    	test_f32_s24d                    c 	 samples 0, channels 8
266666666    	test_f32_s24d                    c 	 samples 0, channels 11
120048019    	test_f32_s24d                    c 	 samples 1, channels 1
92250922     	test_f32_s24d                    c 	 samples 1, channels 2
70571630     	test_f32_s24d                    c 	 samples 1, channels 4
53333333     	test_f32_s24d                    c 	 samples 1, channels 6
42863266     	test_f32_s24d                    c 	 samples 1, channels 8
32435939     	test_f32_s24d                    c 	 samples 1, channels 11
2497564      	test_f32_s24d                    c 	 samples 12, channels 11
3287851      	test_f32_s24d                    c 	 samples 16, channels 8
3226014      	test_f32_s24d                    c 	 samples 22, channels 6
2617389      	test_f32_s24d                    c 	 samples 32, channels 4
859032       	test_f32_s24d                    c 	 samples 47, channels 11
2561541      	test_f32_s24d                    c 	 samples 64, channels 2
850513       	test_f32_s24d                    c 	 samples 65, channels 8
865538       	test_f32_s24d                    c 	 samples 86, channels 6
2909260      	test_f32_s24d                    c 	 samples 128, channels 1
770012       	test_f32_s24d                    c 	 samples 129, channels 4
651678       	test_f32_s24d                    c 	 samples 257, channels 2
107504       	test_f32_s24d                    c 	 samples 373, channels 11
106102       	test_f32_s24d                    c 	 samples 512, channels 8
755469       	test_f32_s24d                    c 	 samples 513, channels 1
108510       	test_f32_s24d                    c 	 samples 683, channels 6
84738        	test_f32_s24d                    c 	 samples 1024, channels 4
82348        	test_f32_s24d                    c 	 samples 2048, channels 2
93726        	test_f32_s24d                    c 	 samples 4096, channels 1
133333333    	test_f32_s32                     c 	 samples 0, channels 1
217864923    	test_f32_s32                     c 	 samples 0, channels 2
218340611    	test_f32_s32                     c 	 samples 0, channels 4
240384615    	test_f32_s32                     c 	 samples 0, channels 6
240384615    	test_f32_s32                     c 	 samples 0, channels 8
240384615    	test_f32_s32                     c 	 samples 0, channels 11
141242937    	test_f32_s32                     c 	 samples 1, channels 1
82712985     	test_f32_s32                     c 	 samples 1, channels 2
82781456     	test_f32_s32                     c 	 samples 1, channels 4
42844901     	test_f32_s32                     c 	 samples 1, channels 6
43649061     	test_f32_s32                     c 	 samples 1, channels 8
29629629     	test_f32_s32                     c 	 samples 1, channels 11
2049642      	test_f32_s32                     c 	 samples 12, channels 11
2857306      	test_f32_s32                     c 	 samples 16, channels 8
2771541      	test_f32_s32                     c 	 samples 22, channels 6
2853962      	test_f32_s32                     c 	 samples 32, channels 4
704681       	test_f32_s32                     c 	 samples 47, channels 11
2857306      	test_f32_s32                     c 	 samples 64, channels 2
704468       	test_f32_s32                     c 	 samples 65, channels 8
710313       	test_f32_s32                     c 	 samples 86, channels 6
2850545      	test_f32_s32                     c 	 samples 128, channels 1
710101       	test_f32_s32                     c 	 samples 129, channels 4
710101       	test_f32_s32                     c 	 samples 257, channels 2
89234        	test_f32_s32                     c 	 samples 373, channels 11
89410        	test_f32_s32                     c 	 samples 512, channels 8
709889       	test_f32_s32                     c 	 samples 513, channels 1
89310        	test_f32_s32                     c 	 samples 683, channels 6
88986        	test_f32_s32                     c 	 samples 1024, channels 4
89397        	test_f32_s32                     c 	 samples 2048, channels 2
89393        	test_f32_s32                     c 	 samples 4096, channels 1
218340611    	test_f32_s32d                    c 	 samples 0, channels 1
240384615    	test_f32_s32d                    c 	 samples 0, channels 2
240384615    	test_f32_s32d                    c 	 samples 0, channels 4
240384615    	test_f32_s32d                    c 	 samples 0, channels 6
240384615    	test_f32_s32d                    c 	 samples 0, channels 8
239808153    	test_f32_s32d                    c 	 samples 0, channels 11
133333333    	test_f32_s32d                    c 	 samples 1, channels 1
92336103     	test_f32_s32d                    c 	 samples 1, channels 2
80000000     	test_f32_s32d                    c 	 samples 1, channels 4
59988002     	test_f32_s32d                    c 	 samples 1, channels 6
48007681     	test_f32_s32d                    c 	 samples 1, channels 8
37509377     	test_f32_s32d                    c 	 samples 1, channels 11
3561126      	test_f32_s32d                    c 	 samples 12, channels 11
3692489      	test_f32_s32d                    c 	 samples 16, channels 8
2334757      	test_f32_s32d                    c 	 samples 22, channels 6
3301419      	test_f32_s32d                    c 	 samples 32, channels 4
944938       	test_f32_s32d                    c 	 samples 47, channels 11
2374056      	test_f32_s32d                    c 	 samples 64, channels 2
950922       	test_f32_s32d                    c 	 samples 65, channels 8
982057       	test_f32_s32d                    c 	 samples 86, channels 6
3247913      	test_f32_s32d                    c 	 samples 128, channels 1
934265       	test_f32_s32d                    c 	 samples 129, channels 4
608398       	test_f32_s32d                    c 	 samples 257, channels 2
121188       	test_f32_s32d                    c 	 samples 373, channels 11
121035       	test_f32_s32d                    c 	 samples 512, channels 8
836288       	test_f32_s32d                    c 	 samples 513, channels 1
120488       	test_f32_s32d                    c 	 samples 683, channels 6
116829       	test_f32_s32d                    c 	 samples 1024, channels 4
76618        	test_f32_s32d                    c 	 samples 2048, channels 2
105695       	test_f32_s32d                    c 	 samples 4096, channels 1
114285714    	test_f32_u8                      c 	 samples 0, channels 1
200000000    	test_f32_u8                      c 	 samples 0, channels 2
218340611    	test_f32_u8                      c 	 samples 0, channels 4
217864923    	test_f32_u8                      c 	 samples 0, channels 6
218340611    	test_f32_u8                      c 	 samples 0, channels 8
218340611    	test_f32_u8                      c 	 samples 0, channels 11
13333333     	test_f32_u8                      c 	 samples 1, channels 1
85689802     	test_f32_u8                      c 	 samples 1, channels 2
59988002     	test_f32_u8                      c 	 samples 1, channels 4
31585596     	test_f32_u8                      c 	 samples 1, channels 6
32425421     	test_f32_u8                      c 	 samples 1, channels 8
20004000     	test_f32_u8                      c 	 samples 1, channels 11
2015235      	test_f32_u8                      c 	 samples 12, channels 11
2079866      	test_f32_u8                      c 	 samples 16, channels 8
2015235      	test_f32_u8                      c 	 samples 22, channels 6
2079866      	test_f32_u8                      c 	 samples 32, channels 4
512631       	test_f32_u8                      c 	 samples 47, channels 11
2079823      	test_f32_u8                      c 	 samples 64, channels 2
512520       	test_f32_u8                      c 	 samples 65, channels 8
516603       	test_f32_u8                      c 	 samples 86, channels 6
2067311      	test_f32_u8                      c 	 samples 128, channels 1
516491       	test_f32_u8                      c 	 samples 129, channels 4
516491       	test_f32_u8                      c 	 samples 257, channels 2
62526        	test_f32_u8                      c 	 samples 373, channels 11
65046        	test_f32_u8                      c 	 samples 512, channels 8
516382       	test_f32_u8                      c 	 samples 513, channels 1
64627        	test_f32_u8                      c 	 samples 683, channels 6
65047        	test_f32_u8                      c 	 samples 1024, channels 4
65047        	test_f32_u8                      c 	 samples 2048, channels 2
64003        	test_f32_u8                      c 	 samples 4096, channels 1
218340611    	test_f32_u8d                     c 	 samples 0, channels 1
217864923    	test_f32_u8d                     c 	 samples 0, channels 2
218340611    	test_f32_u8d                     c 	 samples 0, channels 4
240384615    	test_f32_u8d                     c 	 samples 0, channels 6
239808153    	test_f32_u8d                     c 	 samples 0, channels 8
239808153    	test_f32_u8d                     c 	 samples 0, channels 11
126422250    	test_f32_u8d                     c 	 samples 1, channels 1
77459333     	test_f32_u8d                     c 	 samples 1, channels 2
63171193     	test_f32_u8d                     c 	 samples 1, channels 4
52164840     	test_f32_u8d                     c 	 samples 1, channels 6
38714672     	test_f32_u8d                     c 	 samples 1, channels 8
30385900     	test_f32_u8d                     c 	 samples 1, channels 11
2864098      	test_f32_u8d                     c 	 samples 12, channels 11
2905709      	test_f32_u8d                     c 	 samples 16, channels 8
2768319      	test_f32_u8d                     c 	 samples 22, channels 6
2742957      	test_f32_u8d                     c 	 samples 32, channels 4
756899       	test_f32_u8d                     c 	 samples 47, channels 11
2640403      	test_f32_u8d                     c 	 samples 64, channels 2
744230       	test_f32_u8d                     c 	 samples 65, channels 8
733089       	test_f32_u8d                     c 	 samples 86, channels 6
2718129      	test_f32_u8d                     c 	 samples 128, channels 1
713903       	test_f32_u8d                     c 	 samples 129, channels 4
704676       	test_f32_u8d                     c 	 samples 257, channels 2
95756        	test_f32_u8d                     c 	 samples 373, channels 11
94460        	test_f32_u8d                     c 	 samples 512, channels 8
705507       	test_f32_u8d                     c 	 samples 513, channels 1
92884        	test_f32_u8d                     c 	 samples 683, channels 6
88305        	test_f32_u8d                     c 	 samples 1024, channels 4
88419        	test_f32_u8d                     c 	 samples 2048, channels 2
88880        	test_f32_u8d                     c 	 samples 4096, channels 1
160000000    	test_f32d_s16                    c 	 samples 0, channels 1
160000000    	test_f32d_s16                    rvv 	 samples 0, channels 1
171526586    	test_f32d_s16                    c 	 samples 0, channels 2
171232876    	test_f32d_s16                    rvv 	 samples 0, channels 2
171232876    	test_f32d_s16                    c 	 samples 0, channels 4
160000000    	test_f32d_s16                    rvv 	 samples 0, channels 4
160000000    	test_f32d_s16                    c 	 samples 0, channels 6
160000000    	test_f32d_s16                    rvv 	 samples 0, channels 6
171526586    	test_f32d_s16                    c 	 samples 0, channels 8
171526586    	test_f32d_s16                    rvv 	 samples 0, channels 8
171232876    	test_f32d_s16                    c 	 samples 0, channels 11
160256410    	test_f32d_s16                    rvv 	 samples 0, channels 11
120048019    	test_f32d_s16                    rvv 	 samples 1, channels 1
109170305    	test_f32d_s16                    c 	 samples 1, channels 1
82781456     	test_f32d_s16                    c 	 samples 1, channels 2
82781456     	test_f32d_s16                    rvv 	 samples 1, channels 2
70571630     	test_f32d_s16                    rvv 	 samples 1, channels 4
61538461     	test_f32d_s16                    c 	 samples 1, channels 4
52164840     	test_f32d_s16                    rvv 	 samples 1, channels 6
50000000     	test_f32d_s16                    c 	 samples 1, channels 6
43630017     	test_f32d_s16                    rvv 	 samples 1, channels 8
40683482     	test_f32d_s16                    c 	 samples 1, channels 8
32883919     	test_f32d_s16                    c 	 samples 1, channels 11
32883919     	test_f32d_s16                    rvv 	 samples 1, channels 11
2934186      	test_f32d_s16                    c 	 samples 12, channels 11
1770036      	test_f32d_s16                    rvv 	 samples 12, channels 11
3034256      	test_f32d_s16                    c 	 samples 16, channels 8
2566998      	test_f32d_s16                    rvv 	 samples 16, channels 8
3732736      	test_f32d_s16                    rvv 	 samples 22, channels 6
2919878      	test_f32d_s16                    c 	 samples 22, channels 6
5868544      	test_f32d_s16                    rvv 	 samples 32, channels 4
2981514      	test_f32d_s16                    c 	 samples 32, channels 4
1465287      	test_f32d_s16                    rvv 	 samples 47, channels 11
775741       	test_f32d_s16                    c 	 samples 47, channels 11
11539349     	test_f32d_s16                    rvv 	 samples 64, channels 2
2600374      	test_f32d_s16                    c 	 samples 64, channels 2
1326770      	test_f32d_s16                    rvv 	 samples 65, channels 8
772737       	test_f32d_s16                    c 	 samples 65, channels 8
1869263      	test_f32d_s16                    rvv 	 samples 86, channels 6
776493       	test_f32d_s16                    c 	 samples 86, channels 6
11594202     	test_f32d_s16                    rvv 	 samples 128, channels 1
2553365      	test_f32d_s16                    c 	 samples 128, channels 1
2016942      	test_f32d_s16                    rvv 	 samples 129, channels 4
779769       	test_f32d_s16                    c 	 samples 129, channels 4
2230599      	test_f32d_s16                    rvv 	 samples 257, channels 2
704885       	test_f32d_s16                    c 	 samples 257, channels 2
229964       	test_f32d_s16                    rvv 	 samples 373, channels 11
76711        	test_f32d_s16                    c 	 samples 373, channels 11
291490       	test_f32d_s16                    rvv 	 samples 512, channels 8
32321        	test_f32d_s16                    c 	 samples 512, channels 8
2827014      	test_f32d_s16                    rvv 	 samples 513, channels 1
679347       	test_f32d_s16                    c 	 samples 513, channels 1
309655       	test_f32d_s16                    rvv 	 samples 683, channels 6
34675        	test_f32d_s16                    c 	 samples 683, channels 6
336671       	test_f32d_s16                    rvv 	 samples 1024, channels 4
41273        	test_f32d_s16                    c 	 samples 1024, channels 4
341268       	test_f32d_s16                    rvv 	 samples 2048, channels 2
51417        	test_f32d_s16                    c 	 samples 2048, channels 2
353117       	test_f32d_s16                    rvv 	 samples 4096, channels 1
89085        	test_f32d_s16                    c 	 samples 4096, channels 1
200000000    	test_f32d_s16d                   c 	 samples 0, channels 1
133333333    	test_f32d_s16d                   rvv 	 samples 0, channels 1
218340611    	test_f32d_s16d                   c 	 samples 0, channels 2
200000000    	test_f32d_s16d                   rvv 	 samples 0, channels 2
200000000    	test_f32d_s16d                   rvv 	 samples 0, channels 4
200000000    	test_f32d_s16d                   c 	 samples 0, channels 4
217864923    	test_f32d_s16d                   c 	 samples 0, channels 6
200000000    	test_f32d_s16d                   rvv 	 samples 0, channels 6
200000000    	test_f32d_s16d                   rvv 	 samples 0, channels 8
200000000    	test_f32d_s16d                   c 	 samples 0, channels 8
217864923    	test_f32d_s16d                   c 	 samples 0, channels 11
200000000    	test_f32d_s16d                   rvv 	 samples 0, channels 11
114285714    	test_f32d_s16d                   c 	 samples 1, channels 1
77399380     	test_f32d_s16d                   rvv 	 samples 1, channels 1
80000000     	test_f32d_s16d                   c 	 samples 1, channels 2
68587105     	test_f32d_s16d                   rvv 	 samples 1, channels 2
57175528     	test_f32d_s16d                   rvv 	 samples 1, channels 4
55834729     	test_f32d_s16d                   c 	 samples 1, channels 4
48995590     	test_f32d_s16d                   rvv 	 samples 1, channels 6
45269352     	test_f32d_s16d                   c 	 samples 1, channels 6
39339103     	test_f32d_s16d                   rvv 	 samples 1, channels 8
37495313     	test_f32d_s16d                   c 	 samples 1, channels 8
30385900     	test_f32d_s16d                   rvv 	 samples 1, channels 11
29274004     	test_f32d_s16d                   c 	 samples 1, channels 11
5687311      	test_f32d_s16d                   rvv 	 samples 12, channels 11
2459177      	test_f32d_s16d                   c 	 samples 12, channels 11
7817997      	test_f32d_s16d                   rvv 	 samples 16, channels 8
2534468      	test_f32d_s16d                   c 	 samples 16, channels 8
9959167      	test_f32d_s16d                   rvv 	 samples 22, channels 6
2255757      	test_f32d_s16d                   c 	 samples 22, channels 6
15288182     	test_f32d_s16d                   rvv 	 samples 32, channels 4
2534468      	test_f32d_s16d                   c 	 samples 32, channels 4
5543237      	test_f32d_s16d                   rvv 	 samples 47, channels 11
612122       	test_f32d_s16d                   c 	 samples 47, channels 11
31585596     	test_f32d_s16d                   rvv 	 samples 64, channels 2
2537169      	test_f32d_s16d                   c 	 samples 64, channels 2
3815774      	test_f32d_s16d                   rvv 	 samples 65, channels 8
594388       	test_f32d_s16d                   c 	 samples 65, channels 8
5042355      	test_f32d_s16d                   rvv 	 samples 86, channels 6
613218       	test_f32d_s16d                   c 	 samples 86, channels 6
30003000     	test_f32d_s16d                   rvv 	 samples 128, channels 1
2534468      	test_f32d_s16d                   c 	 samples 128, channels 1
5042355      	test_f32d_s16d                   rvv 	 samples 129, channels 4
616686       	test_f32d_s16d                   c 	 samples 129, channels 4
6107243      	test_f32d_s16d                   rvv 	 samples 257, channels 2
626177       	test_f32d_s16d                   c 	 samples 257, channels 2
824789       	test_f32d_s16d                   rvv 	 samples 373, channels 11
78724        	test_f32d_s16d                   c 	 samples 373, channels 11
868666       	test_f32d_s16d                   rvv 	 samples 512, channels 8
79113        	test_f32d_s16d                   c 	 samples 512, channels 8
6723141      	test_f32d_s16d                   rvv 	 samples 513, channels 1
631117       	test_f32d_s16d                   c 	 samples 513, channels 1
843042       	test_f32d_s16d                   rvv 	 samples 683, channels 6
79089        	test_f32d_s16d                   c 	 samples 683, channels 6
870246       	test_f32d_s16d                   rvv 	 samples 1024, channels 4
79325        	test_f32d_s16d                   c 	 samples 1024, channels 4
861808       	test_f32d_s16d                   rvv 	 samples 2048, channels 2
79113        	test_f32d_s16d                   c 	 samples 2048, channels 2
871505       	test_f32d_s16d                   rvv 	 samples 4096, channels 1
79487        	test_f32d_s16d                   c 	 samples 4096, channels 1
114285714    	test_f32d_s24                    c 	 samples 0, channels 1
160000000    	test_f32d_s24                    c 	 samples 0, channels 2
149925037    	test_f32d_s24                    c 	 samples 0, channels 4
149925037    	test_f32d_s24                    c 	 samples 0, channels 6
160000000    	test_f32d_s24                    c 	 samples 0, channels 8
160000000    	test_f32d_s24                    c 	 samples 0, channels 11
92336103     	test_f32d_s24                    c 	 samples 1, channels 1
68587105     	test_f32d_s24                    c 	 samples 1, channels 2
57175528     	test_f32d_s24                    c 	 samples 1, channels 4
42863266     	test_f32d_s24                    c 	 samples 1, channels 6
34293552     	test_f32d_s24                    c 	 samples 1, channels 8
26666666     	test_f32d_s24                    c 	 samples 1, channels 11
2523786      	test_f32d_s24                    c 	 samples 12, channels 11
2608854      	test_f32d_s24                    c 	 samples 16, channels 8
2526464      	test_f32d_s24                    c 	 samples 22, channels 6
2531837      	test_f32d_s24                    c 	 samples 32, channels 4
671366       	test_f32d_s24                    c 	 samples 47, channels 11
2074473      	test_f32d_s24                    c 	 samples 64, channels 2
666151       	test_f32d_s24                    c 	 samples 65, channels 8
668565       	test_f32d_s24                    c 	 samples 86, channels 6
2409754      	test_f32d_s24                    c 	 samples 128, channels 1
650622       	test_f32d_s24                    c 	 samples 129, channels 4
530887       	test_f32d_s24                    c 	 samples 257, channels 2
66141        	test_f32d_s24                    c 	 samples 373, channels 11
32334        	test_f32d_s24                    c 	 samples 512, channels 8
623896       	test_f32d_s24                    c 	 samples 513, channels 1
32458        	test_f32d_s24                    c 	 samples 683, channels 6
40020        	test_f32d_s24                    c 	 samples 1024, channels 4
45286        	test_f32d_s24                    c 	 samples 2048, channels 2
78172        	test_f32d_s24                    c 	 samples 4096, channels 1
217864923    	test_f32d_s24_32                 c 	 samples 0, channels 1
240384615    	test_f32d_s24_32                 c 	 samples 0, channels 2
240384615    	test_f32d_s24_32                 c 	 samples 0, channels 4
240384615    	test_f32d_s24_32                 c 	 samples 0, channels 6
239808153    	test_f32d_s24_32                 c 	 samples 0, channels 8
239808153    	test_f32d_s24_32                 c 	 samples 0, channels 11
126262626    	test_f32d_s24_32                 c 	 samples 1, channels 1
88888888     	test_f32d_s24_32                 c 	 samples 1, channels 2
70571630     	test_f32d_s24_32                 c 	 samples 1, channels 4
52164840     	test_f32d_s24_32                 c 	 samples 1, channels 6
42105263     	test_f32d_s24_32                 c 	 samples 1, channels 8
32000000     	test_f32d_s24_32                 c 	 samples 1, channels 11
2930574      	test_f32d_s24_32                 c 	 samples 12, channels 11
3019050      	test_f32d_s24_32                 c 	 samples 16, channels 8
2912819      	test_f32d_s24_32                 c 	 samples 22, channels 6
2944900      	test_f32d_s24_32                 c 	 samples 32, channels 4
774737       	test_f32d_s24_32                 c 	 samples 47, channels 11
2730524      	test_f32d_s24_32                 c 	 samples 64, channels 2
776493       	test_f32d_s24_32                 c 	 samples 65, channels 8
776240       	test_f32d_s24_32                 c 	 samples 86, channels 6
2718129      	test_f32d_s24_32                 c 	 samples 128, channels 1
763644       	test_f32d_s24_32                 c 	 samples 129, channels 4
704061       	test_f32d_s24_32                 c 	 samples 257, channels 2
76676        	test_f32d_s24_32                 c 	 samples 373, channels 11
32402        	test_f32d_s24_32                 c 	 samples 512, channels 8
735559       	test_f32d_s24_32                 c 	 samples 513, channels 1
34656        	test_f32d_s24_32                 c 	 samples 683, channels 6
41908        	test_f32d_s24_32                 c 	 samples 1024, channels 4
49834        	test_f32d_s24_32                 c 	 samples 2048, channels 2
88950        	test_f32d_s24_32                 c 	 samples 4096, channels 1
200000000    	test_f32d_s24_32d                c 	 samples 0, channels 1
217864923    	test_f32d_s24_32d                c 	 samples 0, channels 2
200000000    	test_f32d_s24_32d                c 	 samples 0, channels 4
200000000    	test_f32d_s24_32d                c 	 samples 0, channels 6
218340611    	test_f32d_s24_32d                c 	 samples 0, channels 8
217864923    	test_f32d_s24_32d                c 	 samples 0, channels 11
109051254    	test_f32d_s24_32d                c 	 samples 1, channels 1
68587105     	test_f32d_s24_32d                c 	 samples 1, channels 2
47984644     	test_f32d_s24_32d                c 	 samples 1, channels 4
40016006     	test_f32d_s24_32d                c 	 samples 1, channels 6
33333333     	test_f32d_s24_32d                c 	 samples 1, channels 8
25265285     	test_f32d_s24_32d                c 	 samples 1, channels 11
2761896      	test_f32d_s24_32d                c 	 samples 12, channels 11
2850545      	test_f32d_s24_32d                c 	 samples 16, channels 8
2537169      	test_f32d_s24_32d                c 	 samples 22, channels 6
2853881      	test_f32d_s24_32d                c 	 samples 32, channels 4
686931       	test_f32d_s24_32d                c 	 samples 47, channels 11
2853881      	test_f32d_s24_32d                c 	 samples 64, channels 2
643297       	test_f32d_s24_32d                c 	 samples 65, channels 8
689298       	test_f32d_s24_32d                c 	 samples 86, channels 6
2847137      	test_f32d_s24_32d                c 	 samples 128, channels 1
693683       	test_f32d_s24_32d                c 	 samples 129, channels 4
704468       	test_f32d_s24_32d                c 	 samples 257, channels 2
88533        	test_f32d_s24_32d                c 	 samples 373, channels 11
89340        	test_f32d_s24_32d                c 	 samples 512, channels 8
709682       	test_f32d_s24_32d                c 	 samples 513, channels 1
88188        	test_f32d_s24_32d                c 	 samples 683, channels 6
89191        	test_f32d_s24_32d                c 	 samples 1024, channels 4
89270        	test_f32d_s24_32d                c 	 samples 2048, channels 2
89400        	test_f32d_s24_32d                c 	 samples 4096, channels 1
200000000    	test_f32d_s24d                   c 	 samples 0, channels 1
200000000    	test_f32d_s24d                   c 	 samples 0, channels 2
217864923    	test_f32d_s24d                   c 	 samples 0, channels 4
218340611    	test_f32d_s24d                   c 	 samples 0, channels 6
218340611    	test_f32d_s24d                   c 	 samples 0, channels 8
217864923    	test_f32d_s24d                   c 	 samples 0, channels 11
64892926     	test_f32d_s24d                   c 	 samples 1, channels 1
53333333     	test_f32d_s24d                   c 	 samples 1, channels 2
36913990     	test_f32d_s24d                   c 	 samples 1, channels 4
29638411     	test_f32d_s24d                   c 	 samples 1, channels 6
24242424     	test_f32d_s24d                   c 	 samples 1, channels 8
18896447     	test_f32d_s24d                   c 	 samples 1, channels 11
862425       	test_f32d_s24d                   c 	 samples 12, channels 11
883376       	test_f32d_s24d                   c 	 samples 16, channels 8
849906       	test_f32d_s24d                   c 	 samples 22, channels 6
881103       	test_f32d_s24d                   c 	 samples 32, channels 4
221516       	test_f32d_s24d                   c 	 samples 47, channels 11
882083       	test_f32d_s24d                   c 	 samples 64, channels 2
219873       	test_f32d_s24d                   c 	 samples 65, channels 8
219792       	test_f32d_s24d                   c 	 samples 86, channels 6
881103       	test_f32d_s24d                   c 	 samples 128, channels 1
220803       	test_f32d_s24d                   c 	 samples 129, channels 4
221722       	test_f32d_s24d                   c 	 samples 257, channels 2
27680        	test_f32d_s24d                   c 	 samples 373, channels 11
27782        	test_f32d_s24d                   c 	 samples 512, channels 8
219050       	test_f32d_s24d                   c 	 samples 513, channels 1
27752        	test_f32d_s24d                   c 	 samples 683, channels 6
27809        	test_f32d_s24d                   c 	 samples 1024, channels 4
27810        	test_f32d_s24d                   c 	 samples 2048, channels 2
27814        	test_f32d_s24d                   c 	 samples 4096, channels 1
218340611    	test_f32d_s32                    c 	 samples 0, channels 1
150150150    	test_f32d_s32                    rvv 	 samples 0, channels 1
239808153    	test_f32d_s32                    c 	 samples 0, channels 2
160000000    	test_f32d_s32                    rvv 	 samples 0, channels 2
239808153    	test_f32d_s32                    c 	 samples 0, channels 4
160000000    	test_f32d_s32                    rvv 	 samples 0, channels 4
239808153    	test_f32d_s32                    c 	 samples 0, channels 6
160000000    	test_f32d_s32                    rvv 	 samples 0, channels 6
239808153    	test_f32d_s32                    c 	 samples 0, channels 8
171526586    	test_f32d_s32                    rvv 	 samples 0, channels 8
239808153    	test_f32d_s32                    c 	 samples 0, channels 11
160000000    	test_f32d_s32                    rvv 	 samples 0, channels 11
126422250    	test_f32d_s32                    c 	 samples 1, channels 1
120048019    	test_f32d_s32                    rvv 	 samples 1, channels 1
88967971     	test_f32d_s32                    rvv 	 samples 1, channels 2
75018754     	test_f32d_s32                    c 	 samples 1, channels 2
75018754     	test_f32d_s32                    c 	 samples 1, channels 4
72727272     	test_f32d_s32                    rvv 	 samples 1, channels 4
50000000     	test_f32d_s32                    c 	 samples 1, channels 6
48971596     	test_f32d_s32                    rvv 	 samples 1, channels 6
42844901     	test_f32d_s32                    c 	 samples 1, channels 8
40000000     	test_f32d_s32                    rvv 	 samples 1, channels 8
32000000     	test_f32d_s32                    c 	 samples 1, channels 11
31162355     	test_f32d_s32                    rvv 	 samples 1, channels 11
2930574      	test_f32d_s32                    c 	 samples 12, channels 11
1649593      	test_f32d_s32                    rvv 	 samples 12, channels 11
2981514      	test_f32d_s32                    c 	 samples 16, channels 8
2508025      	test_f32d_s32                    rvv 	 samples 16, channels 8
3529702      	test_f32d_s32                    rvv 	 samples 22, channels 6
2916302      	test_f32d_s32                    c 	 samples 22, channels 6
5555864      	test_f32d_s32                    rvv 	 samples 32, channels 4
2891761      	test_f32d_s32                    c 	 samples 32, channels 4
1655272      	test_f32d_s32                    rvv 	 samples 47, channels 11
775488       	test_f32d_s32                    c 	 samples 47, channels 11
11539349     	test_f32d_s32                    rvv 	 samples 64, channels 2
2383449      	test_f32d_s32                    c 	 samples 64, channels 2
1249422      	test_f32d_s32                    rvv 	 samples 65, channels 8
774491       	test_f32d_s32                    c 	 samples 65, channels 8
1779201      	test_f32d_s32                    rvv 	 samples 86, channels 6
773239       	test_f32d_s32                    c 	 samples 86, channels 6
11650937     	test_f32d_s32                    rvv 	 samples 128, channels 1
2702848      	test_f32d_s32                    c 	 samples 128, channels 1
1973788      	test_f32d_s32                    rvv 	 samples 129, channels 4
747943       	test_f32d_s32                    c 	 samples 129, channels 4
2464207      	test_f32d_s32                    rvv 	 samples 257, channels 2
674195       	test_f32d_s32                    c 	 samples 257, channels 2
262109       	test_f32d_s32                    rvv 	 samples 373, channels 11
76878        	test_f32d_s32                    c 	 samples 373, channels 11
290151       	test_f32d_s32                    rvv 	 samples 512, channels 8
32344        	test_f32d_s32                    c 	 samples 512, channels 8
2672724      	test_f32d_s32                    rvv 	 samples 513, channels 1
704061       	test_f32d_s32                    c 	 samples 513, channels 1
295510       	test_f32d_s32                    rvv 	 samples 683, channels 6
34591        	test_f32d_s32                    c 	 samples 683, channels 6
328470       	test_f32d_s32                    rvv 	 samples 1024, channels 4
42069        	test_f32d_s32                    c 	 samples 1024, channels 4
341705       	test_f32d_s32                    rvv 	 samples 2048, channels 2
50800        	test_f32d_s32                    c 	 samples 2048, channels 2
345144       	test_f32d_s32                    rvv 	 samples 4096, channels 1
89032        	test_f32d_s32                    c 	 samples 4096, channels 1
184842883    	test_f32d_s32d                   c 	 samples 0, channels 1
184842883    	test_f32d_s32d                   c 	 samples 0, channels 2
200000000    	test_f32d_s32d                   c 	 samples 0, channels 4
184501845    	test_f32d_s32d                   c 	 samples 0, channels 6
200000000    	test_f32d_s32d                   c 	 samples 0, channels 8
200000000    	test_f32d_s32d                   c 	 samples 0, channels 11
114285714    	test_f32d_s32d                   c 	 samples 1, channels 1
77399380     	test_f32d_s32d                   c 	 samples 1, channels 2
55834729     	test_f32d_s32d                   c 	 samples 1, channels 4
44444444     	test_f32d_s32d                   c 	 samples 1, channels 6
37509377     	test_f32d_s32d                   c 	 samples 1, channels 8
29629629     	test_f32d_s32d                   c 	 samples 1, channels 11
2765180      	test_f32d_s32d                   c 	 samples 12, channels 11
2847137      	test_f32d_s32d                   c 	 samples 16, channels 8
2534468      	test_f32d_s32d                   c 	 samples 22, channels 6
2847137      	test_f32d_s32d                   c 	 samples 32, channels 4
687521       	test_f32d_s32d                   c 	 samples 47, channels 11
2850545      	test_f32d_s32d                   c 	 samples 64, channels 2
667449       	test_f32d_s32d                   c 	 samples 65, channels 8
688904       	test_f32d_s32d                   c 	 samples 86, channels 6
2853962      	test_f32d_s32d                   c 	 samples 128, channels 1
693683       	test_f32d_s32d                   c 	 samples 129, channels 4
704265       	test_f32d_s32d                   c 	 samples 257, channels 2
88546        	test_f32d_s32d                   c 	 samples 373, channels 11
88966        	test_f32d_s32d                   c 	 samples 512, channels 8
709682       	test_f32d_s32d                   c 	 samples 513, channels 1
88917        	test_f32d_s32d                   c 	 samples 683, channels 6
89191        	test_f32d_s32d                   c 	 samples 1024, channels 4
89277        	test_f32d_s32d                   c 	 samples 2048, channels 2
88880        	test_f32d_s32d                   c 	 samples 4096, channels 1
239808153    	test_f32d_u8                     c 	 samples 0, channels 1
266666666    	test_f32d_u8                     c 	 samples 0, channels 2
239808153    	test_f32d_u8                     c 	 samples 0, channels 4
266666666    	test_f32d_u8                     c 	 samples 0, channels 6
266666666    	test_f32d_u8                     c 	 samples 0, channels 8
266666666    	test_f32d_u8                     c 	 samples 0, channels 11
126262626    	test_f32d_u8                     c 	 samples 1, channels 1
80000000     	test_f32d_u8                     c 	 samples 1, channels 2
61538461     	test_f32d_u8                     c 	 samples 1, channels 4
46146746     	test_f32d_u8                     c 	 samples 1, channels 6
34782608     	test_f32d_u8                     c 	 samples 1, channels 8
27586206     	test_f32d_u8                     c 	 samples 1, channels 11
2348465      	test_f32d_u8                     c 	 samples 12, channels 11
2429248      	test_f32d_u8                     c 	 samples 16, channels 8
1910913      	test_f32d_u8                     c 	 samples 22, channels 6
2381122      	test_f32d_u8                     c 	 samples 32, channels 4
610877       	test_f32d_u8                     c 	 samples 47, channels 11
2210042      	test_f32d_u8                     c 	 samples 64, channels 2
618754       	test_f32d_u8                     c 	 samples 65, channels 8
631779       	test_f32d_u8                     c 	 samples 86, channels 6
2310055      	test_f32d_u8                     c 	 samples 128, channels 1
604262       	test_f32d_u8                     c 	 samples 129, channels 4
566469       	test_f32d_u8                     c 	 samples 257, channels 2
64102        	test_f32d_u8                     c 	 samples 373, channels 11
28271        	test_f32d_u8                     c 	 samples 512, channels 8
603656       	test_f32d_u8                     c 	 samples 513, channels 1
26498        	test_f32d_u8                     c 	 samples 683, channels 6
37582        	test_f32d_u8                     c 	 samples 1024, channels 4
42858        	test_f32d_u8                     c 	 samples 2048, channels 2
74266        	test_f32d_u8                     c 	 samples 4096, channels 1
149925037    	test_f32d_u8d                    c 	 samples 0, channels 1
200000000    	test_f32d_u8d                    c 	 samples 0, channels 2
217864923    	test_f32d_u8d                    c 	 samples 0, channels 4
200000000    	test_f32d_u8d                    c 	 samples 0, channels 6
218340611    	test_f32d_u8d                    c 	 samples 0, channels 8
218340611    	test_f32d_u8d                    c 	 samples 0, channels 11
119904076    	test_f32d_u8d                    c 	 samples 1, channels 1
72727272     	test_f32d_u8d                    c 	 samples 1, channels 2
51046452     	test_f32d_u8d                    c 	 samples 1, channels 4
41390728     	test_f32d_u8d                    c 	 samples 1, channels 6
33806626     	test_f32d_u8d                    c 	 samples 1, channels 8
25529742     	test_f32d_u8d                    c 	 samples 1, channels 11
2013530      	test_f32d_u8d                    c 	 samples 12, channels 11
2074430      	test_f32d_u8d                    c 	 samples 16, channels 8
1844848      	test_f32d_u8d                    c 	 samples 22, channels 6
2076239      	test_f32d_u8d                    c 	 samples 32, channels 4
501489       	test_f32d_u8d                    c 	 samples 47, channels 11
1775252      	test_f32d_u8d                    c 	 samples 64, channels 2
487039       	test_f32d_u8d                    c 	 samples 65, channels 8
502227       	test_f32d_u8d                    c 	 samples 86, channels 6
2076239      	test_f32d_u8d                    c 	 samples 128, channels 1
504548       	test_f32d_u8d                    c 	 samples 129, channels 4
512413       	test_f32d_u8d                    c 	 samples 257, channels 2
64421        	test_f32d_u8d                    c 	 samples 373, channels 11
64629        	test_f32d_u8d                    c 	 samples 512, channels 8
516382       	test_f32d_u8d                    c 	 samples 513, channels 1
64662        	test_f32d_u8d                    c 	 samples 683, channels 6
64893        	test_f32d_u8d                    c 	 samples 1024, channels 4
64758        	test_f32d_u8d                    c 	 samples 2048, channels 2
65049        	test_f32d_u8d                    c 	 samples 4096, channels 1
149925037    	test_s16_f32                     c 	 samples 0, channels 1
218340611    	test_s16_f32                     c 	 samples 0, channels 2
200000000    	test_s16_f32                     c 	 samples 0, channels 4
218340611    	test_s16_f32                     c 	 samples 0, channels 6
217864923    	test_s16_f32                     c 	 samples 0, channels 8
218340611    	test_s16_f32                     c 	 samples 0, channels 11
141242937    	test_s16_f32                     c 	 samples 1, channels 1
149925037    	test_s16_f32                     c 	 samples 1, channels 2
149925037    	test_s16_f32                     c 	 samples 1, channels 4
149925037    	test_s16_f32                     c 	 samples 1, channels 6
149925037    	test_s16_f32                     c 	 samples 1, channels 8
96061479     	test_s16_f32                     c 	 samples 1, channels 11
15096618     	test_s16_f32                     c 	 samples 12, channels 11
16553550     	test_s16_f32                     c 	 samples 16, channels 8
14907573     	test_s16_f32                     c 	 samples 22, channels 6
16550810     	test_s16_f32                     c 	 samples 32, channels 4
3877471      	test_s16_f32                     c 	 samples 47, channels 11
16669444     	test_s16_f32                     c 	 samples 64, channels 2
3877471      	test_s16_f32                     c 	 samples 65, channels 8
3877471      	test_s16_f32                     c 	 samples 86, channels 6
15790304     	test_s16_f32                     c 	 samples 128, channels 1
3877471      	test_s16_f32                     c 	 samples 129, channels 4
3871167      	test_s16_f32                     c 	 samples 257, channels 2
509260       	test_s16_f32                     c 	 samples 373, channels 11
510451       	test_s16_f32                     c 	 samples 512, channels 8
3864883      	test_s16_f32                     c 	 samples 513, channels 1
506785       	test_s16_f32                     c 	 samples 683, channels 6
510451       	test_s16_f32                     c 	 samples 1024, channels 4
507859       	test_s16_f32                     c 	 samples 2048, channels 2
507536       	test_s16_f32                     c 	 samples 4096, channels 1
218340611    	test_s16_f32d                    c 	 samples 0, channels 1
171232876    	test_s16_f32d                    rvv 	 samples 0, channels 1
239808153    	test_s16_f32d                    c 	 samples 0, channels 2
184501845    	test_s16_f32d                    rvv 	 samples 0, channels 2
217864923    	test_s16_f32d                    c 	 samples 0, channels 4
171526586    	test_s16_f32d                    rvv 	 samples 0, channels 4
239808153    	test_s16_f32d                    c 	 samples 0, channels 6
184842883    	test_s16_f32d                    rvv 	 samples 0, channels 6
239808153    	test_s16_f32d                    c 	 samples 0, channels 8
184501845    	test_s16_f32d                    rvv 	 samples 0, channels 8
239808153    	test_s16_f32d                    c 	 samples 0, channels 11
184501845    	test_s16_f32d                    rvv 	 samples 0, channels 11
149925037    	test_s16_f32d                    c 	 samples 1, channels 1
141043723    	test_s16_f32d                    rvv 	 samples 1, channels 1
104275286    	test_s16_f32d                    c 	 samples 1, channels 2
100000000    	test_s16_f32d                    rvv 	 samples 1, channels 2
85689802     	test_s16_f32d                    c 	 samples 1, channels 4
82781456     	test_s16_f32d                    rvv 	 samples 1, channels 4
75018754     	test_s16_f32d                    c 	 samples 1, channels 6
66666666     	test_s16_f32d                    rvv 	 samples 1, channels 6
64892926     	test_s16_f32d                    rvv 	 samples 1, channels 8
64850843     	test_s16_f32d                    c 	 samples 1, channels 8
52192066     	test_s16_f32d                    c 	 samples 1, channels 11
48007681     	test_s16_f32d                    rvv 	 samples 1, channels 11
5031699      	test_s16_f32d                    c 	 samples 12, channels 11
2666808      	test_s16_f32d                    rvv 	 samples 12, channels 11
5128468      	test_s16_f32d                    c 	 samples 16, channels 8
2502753      	test_s16_f32d                    rvv 	 samples 16, channels 8
4908457      	test_s16_f32d                    c 	 samples 22, channels 6
4858614      	test_s16_f32d                    rvv 	 samples 22, channels 6
6936736      	test_s16_f32d                    rvv 	 samples 32, channels 4
3921722      	test_s16_f32d                    c 	 samples 32, channels 4
2660919      	test_s16_f32d                    rvv 	 samples 47, channels 11
1353711      	test_s16_f32d                    c 	 samples 47, channels 11
13636983     	test_s16_f32d                    rvv 	 samples 64, channels 2
2774694      	test_s16_f32d                    c 	 samples 64, channels 2
1862024      	test_s16_f32d                    rvv 	 samples 65, channels 8
1331185      	test_s16_f32d                    c 	 samples 65, channels 8
2474390      	test_s16_f32d                    rvv 	 samples 86, channels 6
1322401      	test_s16_f32d                    c 	 samples 86, channels 6
13561160     	test_s16_f32d                    rvv 	 samples 128, channels 1
4047435      	test_s16_f32d                    c 	 samples 128, channels 1
2456640      	test_s16_f32d                    rvv 	 samples 129, channels 4
995500       	test_s16_f32d                    c 	 samples 129, channels 4
2937720      	test_s16_f32d                    rvv 	 samples 257, channels 2
708421       	test_s16_f32d                    c 	 samples 257, channels 2
206285       	test_s16_f32d                    rvv 	 samples 373, channels 11
172089       	test_s16_f32d                    c 	 samples 373, channels 11
237331       	test_s16_f32d                    rvv 	 samples 512, channels 8
170561       	test_s16_f32d                    c 	 samples 512, channels 8
3265519      	test_s16_f32d                    rvv 	 samples 513, channels 1
1056859      	test_s16_f32d                    c 	 samples 513, channels 1
262339       	test_s16_f32d                    rvv 	 samples 683, channels 6
167280       	test_s16_f32d                    c 	 samples 683, channels 6
341122       	test_s16_f32d                    rvv 	 samples 1024, channels 4
126977       	test_s16_f32d                    c 	 samples 1024, channels 4
401696       	test_s16_f32d                    rvv 	 samples 2048, channels 2
89490        	test_s16_f32d                    c 	 samples 2048, channels 2
435280       	test_s16_f32d                    rvv 	 samples 4096, channels 1
132209       	test_s16_f32d                    c 	 samples 4096, channels 1
200000000    	test_s16d_f32                    c 	 samples 0, channels 1
266666666    	test_s16d_f32                    c 	 samples 0, channels 2
266666666    	test_s16d_f32                    c 	 samples 0, channels 4
266666666    	test_s16d_f32                    c 	 samples 0, channels 6
266666666    	test_s16d_f32                    c 	 samples 0, channels 8
266666666    	test_s16d_f32                    c 	 samples 0, channels 11
141242937    	test_s16d_f32                    c 	 samples 1, channels 1
96061479     	test_s16d_f32                    c 	 samples 1, channels 2
82781456     	test_s16d_f32                    c 	 samples 1, channels 4
68587105     	test_s16d_f32                    c 	 samples 1, channels 6
58513750     	test_s16d_f32                    c 	 samples 1, channels 8
47058823     	test_s16d_f32                    c 	 samples 1, channels 11
4762131      	test_s16d_f32                    c 	 samples 12, channels 11
4762131      	test_s16d_f32                    c 	 samples 16, channels 8
4469473      	test_s16d_f32                    c 	 samples 22, channels 6
3509018      	test_s16d_f32                    c 	 samples 32, channels 4
1278020      	test_s16d_f32                    c 	 samples 47, channels 11
2564234      	test_s16d_f32                    c 	 samples 64, channels 2
1234004      	test_s16d_f32                    c 	 samples 65, channels 8
1156684      	test_s16d_f32                    c 	 samples 86, channels 6
4020262      	test_s16d_f32                    c 	 samples 128, channels 1
890590       	test_s16d_f32                    c 	 samples 129, channels 4
653812       	test_s16d_f32                    c 	 samples 257, channels 2
133876       	test_s16d_f32                    c 	 samples 373, channels 11
76752        	test_s16d_f32                    c 	 samples 512, channels 8
1055008      	test_s16d_f32                    c 	 samples 513, channels 1
74665        	test_s16d_f32                    c 	 samples 683, channels 6
70134        	test_s16d_f32                    c 	 samples 1024, channels 4
69066        	test_s16d_f32                    c 	 samples 2048, channels 2
132384       	test_s16d_f32                    c 	 samples 4096, channels 1
200000000    	test_s16d_f32d                   c 	 samples 0, channels 1
217864923    	test_s16d_f32d                   c 	 samples 0, channels 2
218340611    	test_s16d_f32d                   c 	 samples 0, channels 4
217864923    	test_s16d_f32d                   c 	 samples 0, channels 6
218340611    	test_s16d_f32d                   c 	 samples 0, channels 8
218340611    	test_s16d_f32d                   c 	 samples 0, channels 11
133333333    	test_s16d_f32d                   c 	 samples 1, channels 1
75018754     	test_s16d_f32d                   c 	 samples 1, channels 2
51072522     	test_s16d_f32d                   c 	 samples 1, channels 4
42105263     	test_s16d_f32d                   c 	 samples 1, channels 6
34293552     	test_s16d_f32d                   c 	 samples 1, channels 8
26961445     	test_s16d_f32d                   c 	 samples 1, channels 11
12061271     	test_s16d_f32d                   c 	 samples 12, channels 11
17777777     	test_s16d_f32d                   c 	 samples 16, channels 8
14371945     	test_s16d_f32d                   c 	 samples 22, channels 6
15895724     	test_s16d_f32d                   c 	 samples 32, channels 4
3967151      	test_s16d_f32d                   c 	 samples 47, channels 11
16108247     	test_s16d_f32d                   c 	 samples 64, channels 2
3592986      	test_s16d_f32d                   c 	 samples 65, channels 8
3947576      	test_s16d_f32d                   c 	 samples 86, channels 6
15384615     	test_s16d_f32d                   c 	 samples 128, channels 1
3767897      	test_s16d_f32d                   c 	 samples 129, channels 4
3921876      	test_s16d_f32d                   c 	 samples 257, channels 2
477450       	test_s16d_f32d                   c 	 samples 373, channels 11
482926       	test_s16d_f32d                   c 	 samples 512, channels 8
3921722      	test_s16d_f32d                   c 	 samples 513, channels 1
502962       	test_s16d_f32d                   c 	 samples 683, channels 6
489425       	test_s16d_f32d                   c 	 samples 1024, channels 4
495179       	test_s16d_f32d                   c 	 samples 2048, channels 2
511975       	test_s16d_f32d                   c 	 samples 4096, channels 1
126262626    	test_s24_32_f32                  c 	 samples 0, channels 1
200000000    	test_s24_32_f32                  c 	 samples 0, channels 2
218340611    	test_s24_32_f32                  c 	 samples 0, channels 4
217864923    	test_s24_32_f32                  c 	 samples 0, channels 6
218340611    	test_s24_32_f32                  c 	 samples 0, channels 8
218340611    	test_s24_32_f32                  c 	 samples 0, channels 11
109051254    	test_s24_32_f32                  c 	 samples 1, channels 1
119904076    	test_s24_32_f32                  c 	 samples 1, channels 2
114285714    	test_s24_32_f32                  c 	 samples 1, channels 4
120048019    	test_s24_32_f32                  c 	 samples 1, channels 6
120048019    	test_s24_32_f32                  c 	 samples 1, channels 8
59988002     	test_s24_32_f32                  c 	 samples 1, channels 11
7547739      	test_s24_32_f32                  c 	 samples 12, channels 11
8054123      	test_s24_32_f32                  c 	 samples 16, channels 8
7523888      	test_s24_32_f32                  c 	 samples 22, channels 6
8026970      	test_s24_32_f32                  c 	 samples 32, channels 4
1988506      	test_s24_32_f32                  c 	 samples 47, channels 11
8054123      	test_s24_32_f32                  c 	 samples 64, channels 2
1988545      	test_s24_32_f32                  c 	 samples 65, channels 8
1988506      	test_s24_32_f32                  c 	 samples 86, channels 6
7973845      	test_s24_32_f32                  c 	 samples 128, channels 1
1986847      	test_s24_32_f32                  c 	 samples 129, channels 4
1986847      	test_s24_32_f32                  c 	 samples 257, channels 2
251402       	test_s24_32_f32                  c 	 samples 373, channels 11
251877       	test_s24_32_f32                  c 	 samples 512, channels 8
1983575      	test_s24_32_f32                  c 	 samples 513, channels 1
251402       	test_s24_32_f32                  c 	 samples 683, channels 6
251903       	test_s24_32_f32                  c 	 samples 1024, channels 4
248050       	test_s24_32_f32                  c 	 samples 2048, channels 2
251877       	test_s24_32_f32                  c 	 samples 4096, channels 1
239808153    	test_s24_32_f32d                 c 	 samples 0, channels 1
266666666    	test_s24_32_f32d                 c 	 samples 0, channels 2
266666666    	test_s24_32_f32d                 c 	 samples 0, channels 4
266666666    	test_s24_32_f32d                 c 	 samples 0, channels 6
266666666    	test_s24_32_f32d                 c 	 samples 0, channels 8
266666666    	test_s24_32_f32d                 c 	 samples 0, channels 11
160000000    	test_s24_32_f32d                 c 	 samples 1, channels 1
100000000    	test_s24_32_f32d                 c 	 samples 1, channels 2
77399380     	test_s24_32_f32d                 c 	 samples 1, channels 4
63171193     	test_s24_32_f32d                 c 	 samples 1, channels 6
53361792     	test_s24_32_f32d                 c 	 samples 1, channels 8
43649061     	test_s24_32_f32d                 c 	 samples 1, channels 11
4563084      	test_s24_32_f32d                 c 	 samples 12, channels 11
4486115      	test_s24_32_f32d                 c 	 samples 16, channels 8
4138216      	test_s24_32_f32d                 c 	 samples 22, channels 6
3315100      	test_s24_32_f32d                 c 	 samples 32, channels 4
1214638      	test_s24_32_f32d                 c 	 samples 47, channels 11
2771541      	test_s24_32_f32d                 c 	 samples 64, channels 2
1152804      	test_s24_32_f32d                 c 	 samples 65, channels 8
1098961      	test_s24_32_f32d                 c 	 samples 86, channels 6
3686907      	test_s24_32_f32d                 c 	 samples 128, channels 1
777750       	test_s24_32_f32d                 c 	 samples 129, channels 4
708004       	test_s24_32_f32d                 c 	 samples 257, channels 2
153343       	test_s24_32_f32d                 c 	 samples 373, channels 11
147283       	test_s24_32_f32d                 c 	 samples 512, channels 8
971713       	test_s24_32_f32d                 c 	 samples 513, channels 1
137962       	test_s24_32_f32d                 c 	 samples 683, channels 6
110219       	test_s24_32_f32d                 c 	 samples 1024, channels 4
88936        	test_s24_32_f32d                 c 	 samples 2048, channels 2
120706       	test_s24_32_f32d                 c 	 samples 4096, channels 1
149925037    	test_s24_32d_f32                 c 	 samples 0, channels 1
266666666    	test_s24_32d_f32                 c 	 samples 0, channels 2
266666666    	test_s24_32d_f32                 c 	 samples 0, channels 4
267379679    	test_s24_32d_f32                 c 	 samples 0, channels 6
266666666    	test_s24_32d_f32                 c 	 samples 0, channels 8
266666666    	test_s24_32d_f32                 c 	 samples 0, channels 11
149925037    	test_s24_32d_f32                 c 	 samples 1, channels 1
104384133    	test_s24_32d_f32                 c 	 samples 1, channels 2
88888888     	test_s24_32d_f32                 c 	 samples 1, channels 4
70571630     	test_s24_32d_f32                 c 	 samples 1, channels 6
63171193     	test_s24_32d_f32                 c 	 samples 1, channels 8
48971596     	test_s24_32d_f32                 c 	 samples 1, channels 11
4948535      	test_s24_32d_f32                 c 	 samples 12, channels 11
5063803      	test_s24_32d_f32                 c 	 samples 16, channels 8
4762131      	test_s24_32d_f32                 c 	 samples 22, channels 6
3834208      	test_s24_32d_f32                 c 	 samples 32, channels 4
1345369      	test_s24_32d_f32                 c 	 samples 47, channels 11
2758772      	test_s24_32d_f32                 c 	 samples 64, channels 2
1326770      	test_s24_32d_f32                 c 	 samples 65, channels 8
1311544      	test_s24_32d_f32                 c 	 samples 86, channels 6
3658715      	test_s24_32d_f32                 c 	 samples 128, channels 1
994253       	test_s24_32d_f32                 c 	 samples 129, channels 4
708215       	test_s24_32d_f32                 c 	 samples 257, channels 2
105602       	test_s24_32d_f32                 c 	 samples 373, channels 11
66482        	test_s24_32d_f32                 c 	 samples 512, channels 8
956617       	test_s24_32d_f32                 c 	 samples 513, channels 1
67274        	test_s24_32d_f32                 c 	 samples 683, channels 6
64341        	test_s24_32d_f32                 c 	 samples 1024, channels 4
63554        	test_s24_32d_f32                 c 	 samples 2048, channels 2
120731       	test_s24_32d_f32                 c 	 samples 4096, channels 1
184842883    	test_s24_32d_f32d                c 	 samples 0, channels 1
200000000    	test_s24_32d_f32d                c 	 samples 0, channels 2
200000000    	test_s24_32d_f32d                c 	 samples 0, channels 4
200000000    	test_s24_32d_f32d                c 	 samples 0, channels 6
200000000    	test_s24_32d_f32d                c 	 samples 0, channels 8
200400801    	test_s24_32d_f32d                c 	 samples 0, channels 11
109170305    	test_s24_32d_f32d                c 	 samples 1, channels 1
59988002     	test_s24_32d_f32d                c 	 samples 1, channels 2
31585596     	test_s24_32d_f32d                c 	 samples 1, channels 4
21052631     	test_s24_32d_f32d                c 	 samples 1, channels 6
15895724     	test_s24_32d_f32d                c 	 samples 1, channels 8
11539349     	test_s24_32d_f32d                c 	 samples 1, channels 11
5839757      	test_s24_32d_f32d                c 	 samples 12, channels 11
7973845      	test_s24_32d_f32d                c 	 samples 16, channels 8
7101264      	test_s24_32d_f32d                c 	 samples 22, channels 6
7973845      	test_s24_32d_f32d                c 	 samples 32, channels 4
1952896      	test_s24_32d_f32d                c 	 samples 47, channels 11
8000000      	test_s24_32d_f32d                c 	 samples 64, channels 2
1791151      	test_s24_32d_f32d                c 	 samples 65, channels 8
1952896      	test_s24_32d_f32d                c 	 samples 86, channels 6
8000640      	test_s24_32d_f32d                c 	 samples 128, channels 1
1898866      	test_s24_32d_f32d                c 	 samples 129, channels 4
1954499      	test_s24_32d_f32d                c 	 samples 257, channels 2
249054       	test_s24_32d_f32d                c 	 samples 373, channels 11
251455       	test_s24_32d_f32d                c 	 samples 512, channels 8
1981924      	test_s24_32d_f32d                c 	 samples 513, channels 1
249494       	test_s24_32d_f32d                c 	 samples 683, channels 6
251455       	test_s24_32d_f32d                c 	 samples 1024, channels 4
250614       	test_s24_32d_f32d                c 	 samples 2048, channels 2
251428       	test_s24_32d_f32d                c 	 samples 4096, channels 1
104384133    	test_s24_f32                     c 	 samples 0, channels 1
218340611    	test_s24_f32                     c 	 samples 0, channels 2
217864923    	test_s24_f32                     c 	 samples 0, channels 4
218340611    	test_s24_f32                     c 	 samples 0, channels 6
200000000    	test_s24_f32                     c 	 samples 0, channels 8
218340611    	test_s24_f32                     c 	 samples 0, channels 11
141043723    	test_s24_f32                     c 	 samples 1, channels 1
109051254    	test_s24_f32                     c 	 samples 1, channels 2
85763293     	test_s24_f32                     c 	 samples 1, channels 4
88888888     	test_s24_f32                     c 	 samples 1, channels 6
88888888     	test_s24_f32                     c 	 samples 1, channels 8
44444444     	test_s24_f32                     c 	 samples 1, channels 11
5581914      	test_s24_f32                     c 	 samples 12, channels 11
5955571      	test_s24_f32                     c 	 samples 16, channels 8
5581603      	test_s24_f32                     c 	 samples 22, channels 6
5955926      	test_s24_f32                     c 	 samples 32, channels 4
1469788      	test_s24_f32                     c 	 samples 47, channels 11
5955571      	test_s24_f32                     c 	 samples 64, channels 2
1469766      	test_s24_f32                     c 	 samples 65, channels 8
1469788      	test_s24_f32                     c 	 samples 86, channels 6
5896921      	test_s24_f32                     c 	 samples 128, channels 1
1469788      	test_s24_f32                     c 	 samples 129, channels 4
1467954      	test_s24_f32                     c 	 samples 257, channels 2
184938       	test_s24_f32                     c 	 samples 373, channels 11
185338       	test_s24_f32                     c 	 samples 512, channels 8
1490779      	test_s24_f32                     c 	 samples 513, channels 1
184953       	test_s24_f32                     c 	 samples 683, channels 6
185338       	test_s24_f32                     c 	 samples 1024, channels 4
185338       	test_s24_f32                     c 	 samples 2048, channels 2
185338       	test_s24_f32                     c 	 samples 4096, channels 1
160000000    	test_s24_f32d                    c 	 samples 0, channels 1
217864923    	test_s24_f32d                    c 	 samples 0, channels 2
239808153    	test_s24_f32d                    c 	 samples 0, channels 4
240384615    	test_s24_f32d                    c 	 samples 0, channels 6
240384615    	test_s24_f32d                    c 	 samples 0, channels 8
240384615    	test_s24_f32d                    c 	 samples 0, channels 11
133333333    	test_s24_f32d                    c 	 samples 1, channels 1
88888888     	test_s24_f32d                    c 	 samples 1, channels 2
66666666     	test_s24_f32d                    c 	 samples 1, channels 4
54525627     	test_s24_f32d                    c 	 samples 1, channels 6
43630017     	test_s24_f32d                    c 	 samples 1, channels 8
35298270     	test_s24_f32d                    c 	 samples 1, channels 11
3394894      	test_s24_f32d                    c 	 samples 12, channels 11
3524477      	test_s24_f32d                    c 	 samples 16, channels 8
3278796      	test_s24_f32d                    c 	 samples 22, channels 6
2771541      	test_s24_f32d                    c 	 samples 32, channels 4
906051       	test_s24_f32d                    c 	 samples 47, channels 11
2226477      	test_s24_f32d                    c 	 samples 64, channels 2
902649       	test_s24_f32d                    c 	 samples 65, channels 8
871193       	test_s24_f32d                    c 	 samples 86, channels 6
2736801      	test_s24_f32d                    c 	 samples 128, channels 1
705303       	test_s24_f32d                    c 	 samples 129, channels 4
566874       	test_s24_f32d                    c 	 samples 257, channels 2
114965       	test_s24_f32d                    c 	 samples 373, channels 11
115324       	test_s24_f32d                    c 	 samples 512, channels 8
708009       	test_s24_f32d                    c 	 samples 513, channels 1
110396       	test_s24_f32d                    c 	 samples 683, channels 6
91902        	test_s24_f32d                    c 	 samples 1024, channels 4
71605        	test_s24_f32d                    c 	 samples 2048, channels 2
89294        	test_s24_f32d                    c 	 samples 4096, channels 1
184842883    	test_s24d_f32                    c 	 samples 0, channels 1
266666666    	test_s24d_f32                    c 	 samples 0, channels 2
266666666    	test_s24d_f32                    c 	 samples 0, channels 4
266666666    	test_s24d_f32                    c 	 samples 0, channels 6
266666666    	test_s24d_f32                    c 	 samples 0, channels 8
299401197    	test_s24d_f32                    c 	 samples 0, channels 11
126422250    	test_s24d_f32                    c 	 samples 1, channels 1
88888888     	test_s24d_f32                    c 	 samples 1, channels 2
68587105     	test_s24d_f32                    c 	 samples 1, channels 4
55834729     	test_s24d_f32                    c 	 samples 1, channels 6
45289855     	test_s24d_f32                    c 	 samples 1, channels 8
36363636     	test_s24d_f32                    c 	 samples 1, channels 11
3571683      	test_s24d_f32                    c 	 samples 12, channels 11
3582303      	test_s24d_f32                    c 	 samples 16, channels 8
2781176      	test_s24d_f32                    c 	 samples 22, channels 6
2761973      	test_s24d_f32                    c 	 samples 32, channels 4
958901       	test_s24d_f32                    c 	 samples 47, channels 11
2103536      	test_s24d_f32                    c 	 samples 64, channels 2
925625       	test_s24d_f32                    c 	 samples 65, channels 8
901290       	test_s24d_f32                    c 	 samples 86, channels 6
2708999      	test_s24d_f32                    c 	 samples 128, channels 1
706339       	test_s24d_f32                    c 	 samples 129, channels 4
533128       	test_s24d_f32                    c 	 samples 257, channels 2
88844        	test_s24d_f32                    c 	 samples 373, channels 11
21327        	test_s24d_f32                    c 	 samples 512, channels 8
704056       	test_s24d_f32                    c 	 samples 513, channels 1
38716        	test_s24d_f32                    c 	 samples 683, channels 6
11868        	test_s24d_f32                    c 	 samples 1024, channels 4
19039        	test_s24d_f32                    c 	 samples 2048, channels 2
88481        	test_s24d_f32                    c 	 samples 4096, channels 1
184842883    	test_s24d_f32d                   c 	 samples 0, channels 1
218340611    	test_s24d_f32d                   c 	 samples 0, channels 2
217864923    	test_s24d_f32d                   c 	 samples 0, channels 4
218340611    	test_s24d_f32d                   c 	 samples 0, channels 6
217864923    	test_s24d_f32d                   c 	 samples 0, channels 8
218340611    	test_s24d_f32d                   c 	 samples 0, channels 11
100000000    	test_s24d_f32d                   c 	 samples 1, channels 1
63171193     	test_s24d_f32d                   c 	 samples 1, channels 2
46146746     	test_s24d_f32d                   c 	 samples 1, channels 4
35829451     	test_s24d_f32d                   c 	 samples 1, channels 6
29265437     	test_s24d_f32d                   c 	 samples 1, channels 8
22426553     	test_s24d_f32d                   c 	 samples 1, channels 11
4309044      	test_s24d_f32d                   c 	 samples 12, channels 11
5882698      	test_s24d_f32d                   c 	 samples 16, channels 8
5263434      	test_s24d_f32d                   c 	 samples 22, channels 6
5941064      	test_s24d_f32d                   c 	 samples 32, channels 4
1443272      	test_s24d_f32d                   c 	 samples 47, channels 11
5941064      	test_s24d_f32d                   c 	 samples 64, channels 2
1488915      	test_s24d_f32d                   c 	 samples 65, channels 8
1445003      	test_s24d_f32d                   c 	 samples 86, channels 6
5970505      	test_s24d_f32d                   c 	 samples 128, channels 1
1490779      	test_s24d_f32d                   c 	 samples 129, channels 4
1488915      	test_s24d_f32d                   c 	 samples 257, channels 2
181087       	test_s24d_f32d                   c 	 samples 373, channels 11
183328       	test_s24d_f32d                   c 	 samples 512, channels 8
1488006      	test_s24d_f32d                   c 	 samples 513, channels 1
181074       	test_s24d_f32d                   c 	 samples 683, channels 6
184271       	test_s24d_f32d                   c 	 samples 1024, channels 4
183146       	test_s24d_f32d                   c 	 samples 2048, channels 2
183300       	test_s24d_f32d                   c 	 samples 4096, channels 1
160000000    	test_s32_f32                     c 	 samples 0, channels 1
218340611    	test_s32_f32                     c 	 samples 0, channels 2
240384615    	test_s32_f32                     c 	 samples 0, channels 4
239808153    	test_s32_f32                     c 	 samples 0, channels 6
239808153    	test_s32_f32                     c 	 samples 0, channels 8
239808153    	test_s32_f32                     c 	 samples 0, channels 11
126422250    	test_s32_f32                     c 	 samples 1, channels 1
133333333    	test_s32_f32                     c 	 samples 1, channels 2
141043723    	test_s32_f32                     c 	 samples 1, channels 4
141242937    	test_s32_f32                     c 	 samples 1, channels 6
133333333    	test_s32_f32                     c 	 samples 1, channels 8
70571630     	test_s32_f32                     c 	 samples 1, channels 11
9160864      	test_s32_f32                     c 	 samples 12, channels 11
9717228      	test_s32_f32                     c 	 samples 16, channels 8
9125752      	test_s32_f32                     c 	 samples 22, channels 6
9757049      	test_s32_f32                     c 	 samples 32, channels 4
2412196      	test_s32_f32                     c 	 samples 47, channels 11
9717228      	test_s32_f32                     c 	 samples 64, channels 2
2414642      	test_s32_f32                     c 	 samples 65, channels 8
2412196      	test_s32_f32                     c 	 samples 86, channels 6
9717228      	test_s32_f32                     c 	 samples 128, channels 1
2412196      	test_s32_f32                     c 	 samples 129, channels 4
2412196      	test_s32_f32                     c 	 samples 257, channels 2
304315       	test_s32_f32                     c 	 samples 373, channels 11
298933       	test_s32_f32                     c 	 samples 512, channels 8
2407318      	test_s32_f32                     c 	 samples 513, channels 1
304470       	test_s32_f32                     c 	 samples 683, channels 6
305051       	test_s32_f32                     c 	 samples 1024, channels 4
305050       	test_s32_f32                     c 	 samples 2048, channels 2
305011       	test_s32_f32                     c 	 samples 4096, channels 1
239808153    	test_s32_f32d                    c 	 samples 0, channels 1
109170305    	test_s32_f32d                    rvv 	 samples 0, channels 1
239808153    	test_s32_f32d                    c 	 samples 0, channels 2
149925037    	test_s32_f32d                    rvv 	 samples 0, channels 2
266666666    	test_s32_f32d                    c 	 samples 0, channels 4
149925037    	test_s32_f32d                    rvv 	 samples 0, channels 4
266666666    	test_s32_f32d                    c 	 samples 0, channels 6
149925037    	test_s32_f32d                    rvv 	 samples 0, channels 6
299401197    	test_s32_f32d                    c 	 samples 0, channels 8
160000000    	test_s32_f32d                    rvv 	 samples 0, channels 8
267379679    	test_s32_f32d                    c 	 samples 0, channels 11
150150150    	test_s32_f32d                    rvv 	 samples 0, channels 11
150150150    	test_s32_f32d                    c 	 samples 1, channels 1
133333333    	test_s32_f32d                    rvv 	 samples 1, channels 1
114285714    	test_s32_f32d                    c 	 samples 1, channels 2
100000000    	test_s32_f32d                    rvv 	 samples 1, channels 2
88888888     	test_s32_f32d                    c 	 samples 1, channels 4
72727272     	test_s32_f32d                    rvv 	 samples 1, channels 4
68540095     	test_s32_f32d                    c 	 samples 1, channels 6
60024009     	test_s32_f32d                    rvv 	 samples 1, channels 6
58548009     	test_s32_f32d                    c 	 samples 1, channels 8
52192066     	test_s32_f32d                    rvv 	 samples 1, channels 8
47058823     	test_s32_f32d                    c 	 samples 1, channels 11
42105263     	test_s32_f32d                    rvv 	 samples 1, channels 11
4781257      	test_s32_f32d                    c 	 samples 12, channels 11
2569703      	test_s32_f32d                    rvv 	 samples 12, channels 11
4790648      	test_s32_f32d                    c 	 samples 16, channels 8
3550505      	test_s32_f32d                    rvv 	 samples 16, channels 8
4687792      	test_s32_f32d                    rvv 	 samples 22, channels 6
4494584      	test_s32_f32d                    c 	 samples 22, channels 6
6917064      	test_s32_f32d                    rvv 	 samples 32, channels 4
3509018      	test_s32_f32d                    c 	 samples 32, channels 4
2594774      	test_s32_f32d                    rvv 	 samples 47, channels 11
1281426      	test_s32_f32d                    c 	 samples 47, channels 11
13408420     	test_s32_f32d                    rvv 	 samples 64, channels 2
2575262      	test_s32_f32d                    c 	 samples 64, channels 2
1235269      	test_s32_f32d                    c 	 samples 65, channels 8
1075326      	test_s32_f32d                    rvv 	 samples 65, channels 8
2436706      	test_s32_f32d                    rvv 	 samples 86, channels 6
1200667      	test_s32_f32d                    c 	 samples 86, channels 6
13333333     	test_s32_f32d                    rvv 	 samples 128, channels 1
4054327      	test_s32_f32d                    c 	 samples 128, channels 1
2421893      	test_s32_f32d                    rvv 	 samples 129, channels 4
899936       	test_s32_f32d                    c 	 samples 129, channels 4
2874389      	test_s32_f32d                    rvv 	 samples 257, channels 2
655239       	test_s32_f32d                    c 	 samples 257, channels 2
162953       	test_s32_f32d                    c 	 samples 373, channels 11
108241       	test_s32_f32d                    rvv 	 samples 373, channels 11
158383       	test_s32_f32d                    c 	 samples 512, channels 8
140309       	test_s32_f32d                    rvv 	 samples 512, channels 8
3187454      	test_s32_f32d                    rvv 	 samples 513, channels 1
1055932      	test_s32_f32d                    c 	 samples 513, channels 1
181238       	test_s32_f32d                    rvv 	 samples 683, channels 6
151485       	test_s32_f32d                    c 	 samples 683, channels 6
245966       	test_s32_f32d                    rvv 	 samples 1024, channels 4
125978       	test_s32_f32d                    c 	 samples 1024, channels 4
293523       	test_s32_f32d                    rvv 	 samples 2048, channels 2
82740        	test_s32_f32d                    c 	 samples 2048, channels 2
408952       	test_s32_f32d                    rvv 	 samples 4096, channels 1
133742       	test_s32_f32d                    c 	 samples 4096, channels 1
218340611    	test_s32d_f32                    c 	 samples 0, channels 1
239808153    	test_s32d_f32                    c 	 samples 0, channels 2
239808153    	test_s32d_f32                    c 	 samples 0, channels 4
239808153    	test_s32d_f32                    c 	 samples 0, channels 6
239808153    	test_s32d_f32                    c 	 samples 0, channels 8
239808153    	test_s32d_f32                    c 	 samples 0, channels 11
150150150    	test_s32d_f32                    c 	 samples 1, channels 1
120048019    	test_s32d_f32                    c 	 samples 1, channels 2
88888888     	test_s32d_f32                    c 	 samples 1, channels 4
77399380     	test_s32d_f32                    c 	 samples 1, channels 6
68587105     	test_s32d_f32                    c 	 samples 1, channels 8
53361792     	test_s32d_f32                    c 	 samples 1, channels 11
5581603      	test_s32d_f32                    c 	 samples 12, channels 11
5530361      	test_s32d_f32                    c 	 samples 16, channels 8
5063547      	test_s32d_f32                    c 	 samples 22, channels 6
3852525      	test_s32d_f32                    c 	 samples 32, channels 4
1517151      	test_s32d_f32                    c 	 samples 47, channels 11
2761973      	test_s32d_f32                    c 	 samples 64, channels 2
1453741      	test_s32d_f32                    c 	 samples 65, channels 8
1392195      	test_s32d_f32                    c 	 samples 86, channels 6
4000320      	test_s32d_f32                    c 	 samples 128, channels 1
992201       	test_s32d_f32                    c 	 samples 129, channels 4
706549       	test_s32d_f32                    c 	 samples 257, channels 2
112513       	test_s32d_f32                    c 	 samples 373, channels 11
75277        	test_s32d_f32                    c 	 samples 512, channels 8
1053618      	test_s32d_f32                    c 	 samples 513, channels 1
74222        	test_s32d_f32                    c 	 samples 683, channels 6
70013        	test_s32d_f32                    c 	 samples 1024, channels 4
63984        	test_s32d_f32                    c 	 samples 2048, channels 2
133444       	test_s32d_f32                    c 	 samples 4096, channels 1
200000000    	test_s32d_f32d                   c 	 samples 0, channels 1
218340611    	test_s32d_f32d                   c 	 samples 0, channels 2
217864923    	test_s32d_f32d                   c 	 samples 0, channels 4
200000000    	test_s32d_f32d                   c 	 samples 0, channels 6
218340611    	test_s32d_f32d                   c 	 samples 0, channels 8
217864923    	test_s32d_f32d                   c 	 samples 0, channels 11
133333333    	test_s32d_f32d                   c 	 samples 1, channels 1
70621468     	test_s32d_f32d                   c 	 samples 1, channels 2
37495313     	test_s32d_f32d                   c 	 samples 1, channels 4
25265285     	test_s32d_f32d                   c 	 samples 1, channels 6
19357336     	test_s32d_f32d                   c 	 samples 1, channels 8
14035087     	test_s32d_f32d                   c 	 samples 1, channels 11
7080147      	test_s32d_f32d                   c 	 samples 12, channels 11
9600614      	test_s32d_f32d                   c 	 samples 16, channels 8
8602890      	test_s32d_f32d                   c 	 samples 22, channels 6
9600614      	test_s32d_f32d                   c 	 samples 32, channels 4
2371635      	test_s32d_f32d                   c 	 samples 47, channels 11
9717228      	test_s32d_f32d                   c 	 samples 64, channels 2
2174054      	test_s32d_f32d                   c 	 samples 65, channels 8
2373999      	test_s32d_f32d                   c 	 samples 86, channels 6
9677731      	test_s32d_f32d                   c 	 samples 128, channels 1
2303404      	test_s32d_f32d                   c 	 samples 129, channels 4
2371635      	test_s32d_f32d                   c 	 samples 257, channels 2
302094       	test_s32d_f32d                   c 	 samples 373, channels 11
304972       	test_s32d_f32d                   c 	 samples 512, channels 8
2404944      	test_s32d_f32d                   c 	 samples 513, channels 1
302703       	test_s32d_f32d                   c 	 samples 683, channels 6
305011       	test_s32d_f32d                   c 	 samples 1024, channels 4
303353       	test_s32d_f32d                   c 	 samples 2048, channels 2
304972       	test_s32d_f32d                   c 	 samples 4096, channels 1
109051254    	test_u8_f32                      c 	 samples 0, channels 1
200400801    	test_u8_f32                      c 	 samples 0, channels 2
218340611    	test_u8_f32                      c 	 samples 0, channels 4
200000000    	test_u8_f32                      c 	 samples 0, channels 6
217864923    	test_u8_f32                      c 	 samples 0, channels 8
200000000    	test_u8_f32                      c 	 samples 0, channels 11
141043723    	test_u8_f32                      c 	 samples 1, channels 1
149925037    	test_u8_f32                      c 	 samples 1, channels 2
119904076    	test_u8_f32                      c 	 samples 1, channels 4
133333333    	test_u8_f32                      c 	 samples 1, channels 6
133333333    	test_u8_f32                      c 	 samples 1, channels 8
85689802     	test_u8_f32                      c 	 samples 1, channels 11
11112345     	test_u8_f32                      c 	 samples 12, channels 11
11650937     	test_u8_f32                      c 	 samples 16, channels 8
11112345     	test_u8_f32                      c 	 samples 22, channels 6
11706860     	test_u8_f32                      c 	 samples 32, channels 4
2895193      	test_u8_f32                      c 	 samples 47, channels 11
11652295     	test_u8_f32                      c 	 samples 64, channels 2
2891761      	test_u8_f32                      c 	 samples 65, channels 8
2891677      	test_u8_f32                      c 	 samples 86, channels 6
11539349     	test_u8_f32                      c 	 samples 128, channels 1
2891677      	test_u8_f32                      c 	 samples 129, channels 4
2891761      	test_u8_f32                      c 	 samples 257, channels 2
366433       	test_u8_f32                      c 	 samples 373, channels 11
367668       	test_u8_f32                      c 	 samples 512, channels 8
2884837      	test_u8_f32                      c 	 samples 513, channels 1
351360       	test_u8_f32                      c 	 samples 683, channels 6
367499       	test_u8_f32                      c 	 samples 1024, channels 4
367217       	test_u8_f32                      c 	 samples 2048, channels 2
367162       	test_u8_f32                      c 	 samples 4096, channels 1
218340611    	test_u8_f32d                     c 	 samples 0, channels 1
239808153    	test_u8_f32d                     c 	 samples 0, channels 2
266666666    	test_u8_f32d                     c 	 samples 0, channels 4
266666666    	test_u8_f32d                     c 	 samples 0, channels 6
266666666    	test_u8_f32d                     c 	 samples 0, channels 8
266666666    	test_u8_f32d                     c 	 samples 0, channels 11
149925037    	test_u8_f32d                     c 	 samples 1, channels 1
100000000    	test_u8_f32d                     c 	 samples 1, channels 2
88888888     	test_u8_f32d                     c 	 samples 1, channels 4
68587105     	test_u8_f32d                     c 	 samples 1, channels 6
57175528     	test_u8_f32d                     c 	 samples 1, channels 8
47058823     	test_u8_f32d                     c 	 samples 1, channels 11
4762131      	test_u8_f32d                     c 	 samples 12, channels 11
4781028      	test_u8_f32d                     c 	 samples 16, channels 8
4452954      	test_u8_f32d                     c 	 samples 22, channels 6
3468368      	test_u8_f32d                     c 	 samples 32, channels 4
1280081      	test_u8_f32d                     c 	 samples 47, channels 11
2558788      	test_u8_f32d                     c 	 samples 64, channels 2
1234628      	test_u8_f32d                     c 	 samples 65, channels 8
1200062      	test_u8_f32d                     c 	 samples 86, channels 6
4027061      	test_u8_f32d                     c 	 samples 128, channels 1
992614       	test_u8_f32d                     c 	 samples 129, channels 4
653274       	test_u8_f32d                     c 	 samples 257, channels 2
162171       	test_u8_f32d                     c 	 samples 373, channels 11
157530       	test_u8_f32d                     c 	 samples 512, channels 8
1054540      	test_u8_f32d                     c 	 samples 513, channels 1
150904       	test_u8_f32d                     c 	 samples 683, channels 6
122737       	test_u8_f32d                     c 	 samples 1024, channels 4
82746        	test_u8_f32d                     c 	 samples 2048, channels 2
132986       	test_u8_f32d                     c 	 samples 4096, channels 1
218340611    	test_u8d_f32                     c 	 samples 0, channels 1
240384615    	test_u8d_f32                     c 	 samples 0, channels 2
239808153    	test_u8d_f32                     c 	 samples 0, channels 4
240384615    	test_u8d_f32                     c 	 samples 0, channels 6
240384615    	test_u8d_f32                     c 	 samples 0, channels 8
239808153    	test_u8d_f32                     c 	 samples 0, channels 11
150150150    	test_u8d_f32                     c 	 samples 1, channels 1
88888888     	test_u8d_f32                     c 	 samples 1, channels 2
85689802     	test_u8d_f32                     c 	 samples 1, channels 4
68540095     	test_u8d_f32                     c 	 samples 1, channels 6
63171193     	test_u8d_f32                     c 	 samples 1, channels 8
53333333     	test_u8d_f32                     c 	 samples 1, channels 11
5581603      	test_u8d_f32                     c 	 samples 12, channels 11
5517545      	test_u8d_f32                     c 	 samples 16, channels 8
5117445      	test_u8d_f32                     c 	 samples 22, channels 6
3834061      	test_u8d_f32                     c 	 samples 32, channels 4
1518095      	test_u8d_f32                     c 	 samples 47, channels 11
3256586      	test_u8d_f32                     c 	 samples 64, channels 2
1448498      	test_u8d_f32                     c 	 samples 65, channels 8
1387366      	test_u8d_f32                     c 	 samples 86, channels 6
4006891      	test_u8d_f32                     c 	 samples 128, channels 1
992614       	test_u8d_f32                     c 	 samples 129, channels 4
844523       	test_u8d_f32                     c 	 samples 257, channels 2
180082       	test_u8d_f32                     c 	 samples 373, channels 11
77172        	test_u8d_f32                     c 	 samples 512, channels 8
1053152      	test_u8d_f32                     c 	 samples 513, channels 1
76554        	test_u8d_f32                     c 	 samples 683, channels 6
73439        	test_u8d_f32                     c 	 samples 1024, channels 4
65661        	test_u8d_f32                     c 	 samples 2048, channels 2
132721       	test_u8d_f32                     c 	 samples 4096, channels 1
149925037    	test_u8d_f32d                    c 	 samples 0, channels 1
200000000    	test_u8d_f32d                    c 	 samples 0, channels 2
217864923    	test_u8d_f32d                    c 	 samples 0, channels 4
218340611    	test_u8d_f32d                    c 	 samples 0, channels 6
200000000    	test_u8d_f32d                    c 	 samples 0, channels 8
218340611    	test_u8d_f32d                    c 	 samples 0, channels 11
126422250    	test_u8d_f32d                    c 	 samples 1, channels 1
77399380     	test_u8d_f32d                    c 	 samples 1, channels 2
45269352     	test_u8d_f32d                    c 	 samples 1, channels 4
31585596     	test_u8d_f32d                    c 	 samples 1, channels 6
24242424     	test_u8d_f32d                    c 	 samples 1, channels 8
18321729     	test_u8d_f32d                    c 	 samples 1, channels 11
8791981      	test_u8d_f32d                    c 	 samples 12, channels 11
11941724     	test_u8d_f32d                    c 	 samples 16, channels 8
10958904     	test_u8d_f32d                    c 	 samples 22, channels 6
11882129     	test_u8d_f32d                    c 	 samples 32, channels 4
2937806      	test_u8d_f32d                    c 	 samples 47, channels 11
11764705     	test_u8d_f32d                    c 	 samples 64, channels 2
2724350      	test_u8d_f32d                    c 	 samples 65, channels 8
3022791      	test_u8d_f32d                    c 	 samples 86, channels 6
11941724     	test_u8d_f32d                    c 	 samples 128, channels 1
2891761      	test_u8d_f32d                    c 	 samples 129, channels 4
2864180      	test_u8d_f32d                    c 	 samples 257, channels 2
376609       	test_u8d_f32d                    c 	 samples 373, channels 11
364540       	test_u8d_f32d                    c 	 samples 512, channels 8
2930574      	test_u8d_f32d                    c 	 samples 513, channels 1
372345       	test_u8d_f32d                    c 	 samples 683, channels 6
365206       	test_u8d_f32d                    c 	 samples 1024, channels 4
360327       	test_u8d_f32d                    c 	 samples 2048, channels 2
355840       	test_u8d_f32d                    c 	 samples 4096, channels 1
got get CPU flags 1
```

</details>

<a id="on-2"></a>

## 2. benchmark-resample.test · PASS

Measure audio resampling performance.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-resample
```

<details>
<summary>Command output · exit 0</summary>

```text
54555373     	native           c 	22050->48000 samples 0, channels 2
1861278      	native           c 	22050->48000 samples 1, channels 2
14551        	native           c 	22050->48000 samples 128, channels 2
3640         	native           c 	22050->48000 samples 513, channels 2
992          	native           c 	22050->48000 samples 4096, channels 2
22222222     	native           c 	44100->44100 samples 0, channels 2
10959504     	native           c 	44100->44100 samples 1, channels 2
4943642      	native           c 	44100->44100 samples 128, channels 2
2308935      	native           c 	44100->44100 samples 513, channels 2
334117       	native           c 	44100->44100 samples 4096, channels 2
51612903     	native           c 	44100->48000 samples 0, channels 2
1963305      	native           c 	44100->48000 samples 1, channels 2
28195        	native           c 	44100->48000 samples 128, channels 2
7063         	native           c 	44100->48000 samples 513, channels 2
965          	native           c 	44100->48000 samples 4096, channels 2
52178450     	native           c 	48000->44100 samples 0, channels 2
3550505      	native           c 	48000->44100 samples 1, channels 2
30575        	native           c 	48000->44100 samples 128, channels 2
7653         	native           c 	48000->44100 samples 513, channels 2
959          	native           c 	48000->44100 samples 4096, channels 2
50000000     	native           c 	96000->44100 samples 0, channels 2
3925031      	native           c 	96000->44100 samples 1, channels 2
31718        	native           c 	96000->44100 samples 128, channels 2
7958         	native           c 	96000->44100 samples 513, channels 2
999          	native           c 	96000->44100 samples 4096, channels 2
50530570     	native           c 	96000->48000 samples 0, channels 2
4629093      	native           c 	96000->48000 samples 1, channels 2
34180        	native           c 	96000->48000 samples 128, channels 2
8576         	native           c 	96000->48000 samples 513, channels 2
1074         	native           c 	96000->48000 samples 4096, channels 2
got get CPU flags 1
```

</details>

<a id="on-3"></a>

## 3. test-audioadapter.test · PASS

Check audio adapter behavior.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioadapter
```

<details>
<summary>Command output · exit 0</summary>

```text
[D] spa.test-source [test-source.c:844 impl_init()] 0x2b0c543010: init
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x2b0c543010: add listener 0x3fee74a098
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3f99239010: port config direction:0 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3f99239010: add port 0:0 position:UNK 0 0 0
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3f99239010: port config direction:1 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3f99239010: add port 1:0 position:UNK 0 0 0
[I] spa.audioadapter [audioadapter.c:2192 impl_init()] 0x2b0c543a60: loaded converter audio.convert, hnd 0x3f99239010, convert 0x3f99239028
[D] spa.audioadapter [audioadapter.c:639 configure_convert()] 0x2b0c543a60: configure convert 0x3f99239028
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3f99239010: port config direction:1 monitor:0 control:0 mode:0 1
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x2b0c543010: add listener 0x2b0c543ac8
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x2b0c543a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x2b0c543a60: follower info Output
[D] spa.audioadapter [audioadapter.c:1378 follower_info()] param 1 changed
[D] spa.audioadapter [audioadapter.c:1378 follower_info()] param 2 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 1 flags:00000003
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000007
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x2b0c543a60: follower port info Output 0x2b0c5431c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:1455 follower_port_info()] new EnumFormat from follower
[D] spa.audioadapter [audioadapter.c:1461 follower_port_info()] param 3 changed
[D] spa.audioadapter [audioadapter.c:1461 follower_port_info()] param 4 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 0 flags:00000003
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 3 flags:00000005
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x3f99239010: add listener 0x2b0c543f58
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x2b0c543a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 10 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 11 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 1 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 2 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 1 flags:00000002
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000006
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 4 flags:00000003
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 5 flags:00000007
[D] spa.audioadapter [audioadapter.c:1205 follower_convert_port_info()] 0x2b0c543a60: convert port info Output 0x2b0c5441e8 0000000d
[I] spa.audioadapter [audioadapter.c:1253 follower_convert_port_info()] new EnumFormat from converter
[D] spa.audioadapter [audioadapter.c:1257 follower_convert_port_info()] param 3 changed
[D] spa.audioadapter [audioadapter.c:663 recalc_latency()] 0x2b0c543a60: 0:0
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x3f99239010: add listener 0x3fee749988
[D] spa.audioconvert [audioconvert.c:2857 impl_node_port_enum_params()] 0x3f99239010: enum params port 0.0 0 15
[D] spa.test-source [test-source.c:604 impl_node_port_set_param()] 0x2b0c543010: set param 15
[D] spa.audioadapter [audioadapter.c:1242 follower_convert_port_info()] latency: -2 (No such file or directory)
[D] spa.audioadapter [audioadapter.c:1257 follower_convert_port_info()] param 15 changed
[D] spa.audioadapter [audioadapter.c:700 recalc_tag()] 0x2b0c543a60: 0:0
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x3f99239010: add listener 0x3fee749548
[D] spa.audioconvert [audioconvert.c:2857 impl_node_port_enum_params()] 0x3f99239010: enum params port 0.0 0 17
[D] spa.test-source [test-source.c:604 impl_node_port_set_param()] 0x2b0c543010: set param 17
[D] spa.audioadapter [audioadapter.c:1249 follower_convert_port_info()] tag: -2 (No such file or directory)
[D] spa.audioadapter [audioadapter.c:1257 follower_convert_port_info()] param 17 changed
[D] spa.audioadapter [audioadapter.c:735 reconfigure_mode()] 0x2b0c543a60: passthrough mode 0
[D] spa.audioadapter [audioadapter.c:578 configure_format()] 0x2b0c543a60: configure format:
[D] spa.audioadapter [audioadapter.c:639 configure_convert()] 0x2b0c543a60: configure convert 0x3f99239028
[D] spa.audioadapter [audioadapter.c:282 link_io()] 0x2b0c543a60: controls
[D] spa.audioadapter [audioadapter.c:299 link_io()] 0x2b0c543a60: set RateMatch on follower disabled -2 No such file or directory
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000005
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000007
[D] spa.audioadapter [audioadapter.c:782 reconfigure_mode()] 0x2b0c543a60: passthrough mode 0
[D] spa.audioadapter [audioadapter.c:282 link_io()] 0x2b0c543a60: controls
[D] spa.audioadapter [audioadapter.c:299 link_io()] 0x2b0c543a60: set RateMatch on follower disabled -2 No such file or directory
[T] spa.audioadapter [audioadapter.c:1592 impl_node_add_listener()] 0x2b0c543a60: add listener 0x3fee74a148
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x2b0c543010: add listener 0x3fee74a088
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x2b0c543a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x2b0c543a60: follower info Output
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
input 0, output 129
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x2b0c543a60: follower port info Output 0x2b0c5431c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
input 0, output 129
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x3f99239010: add listener 0x3fee74a088
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x2b0c543a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
input 0, output 129
[D] spa.audioadapter [audioadapter.c:1205 follower_convert_port_info()] 0x2b0c543a60: convert port info Output 0x2b0c5441e8 0000000d
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:1 change:00000000
input 0, output 129
[D][test-audioadapter.c:190 test_split_setup()] set profile 6@48000
[D] spa.audioadapter [audioadapter.c:794 impl_node_set_param()] 0x2b0c543a60: set param 11
[D] spa.audioadapter [audioadapter.c:735 reconfigure_mode()] 0x2b0c543a60: passthrough mode 0
[D] spa.audioadapter [audioadapter.c:578 configure_format()] 0x2b0c543a60: configure format:
[D] spa.audioadapter [audioadapter.c:639 configure_convert()] 0x2b0c543a60: configure convert 0x3f99239028
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3f99239010: port config direction:1 monitor:0 control:0 mode:3 0
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x2b0c543a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 11 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 2 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000006
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 5 flags:00000006
[D] spa.audioadapter [audioadapter.c:282 link_io()] 0x2b0c543a60: controls
[D] spa.audioadapter [audioadapter.c:299 link_io()] 0x2b0c543a60: set RateMatch on follower disabled -2 No such file or directory
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000005
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000007
[D] spa.audioadapter [audioadapter.c:782 reconfigure_mode()] 0x2b0c543a60: passthrough mode 0
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3f99239010: port config direction:1 monitor:0 control:0 mode:3 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3f99239010: add port 1:0 position:FL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3f99239010: add port 1:1 position:FR 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3f99239010: add port 1:2 position:FC 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3f99239010: add port 1:3 position:LFE 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3f99239010: add port 1:4 position:SL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3f99239010: add port 1:5 position:SR 1 0 0
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:0
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:1
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:2
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:3
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:4
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:5
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x2b0c543a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 11 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 2 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000006
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 5 flags:00000007
[D] spa.audioadapter [audioadapter.c:663 recalc_latency()] 0x2b0c543a60: 1:0
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x2b0c543010: add listener 0x3fee749028
[D] spa.audioconvert [audioconvert.c:3137 impl_node_port_set_param()] 0x3f99239010: set param port 0.0 15
[D] spa.audioconvert [audioconvert.c:2947 port_set_latency()] 0x3f99239010: set latency direction:0 id:0 (nil)
[D] spa.audioconvert [audioconvert.c:2963 port_set_latency()] 0x3f99239010: set output latency 0.000000-0.000000 0-0 0-0
[D] spa.audioconvert [audioconvert.c:1083 recalc_latencies()] 0x3f99239010: combined output latency 0.000000-0.000000 0-0 0-0
[T] spa.audioadapter [audioadapter.c:1592 impl_node_add_listener()] 0x2b0c543a60: add listener 0x3fee749a98
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x2b0c543010: add listener 0x3fee749968
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x2b0c543a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x2b0c543a60: follower info Output
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x2b0c543a60: follower port info Output 0x2b0c5431c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x3f99239010: add listener 0x3fee749968
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x2b0c543a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:1205 follower_convert_port_info()] 0x2b0c543a60: convert port info Output 0x2b0c5441e8 0000000d
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:0
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:1
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:2
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:3
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:4
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:5
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:1 change:00000000
[D][test-audioadapter.c:216 test_split_setup()] set format 2@44100
[D] spa.audioadapter [audioadapter.c:794 impl_node_set_param()] 0x2b0c543a60: set param 4
[D][test-audioadapter.c:218 test_split_setup()] result 0
[D][test-audioadapter.c:248 test_passthrough_setup()] set profile 2@44100
[D] spa.audioadapter [audioadapter.c:794 impl_node_set_param()] 0x2b0c543a60: set param 11
[D] spa.audioadapter [audioadapter.c:735 reconfigure_mode()] 0x2b0c543a60: passthrough mode 1
[D] spa.audioadapter [audioadapter.c:639 configure_convert()] 0x2b0c543a60: configure convert 0x3f99239028
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3f99239010: port config direction:1 monitor:0 control:0 mode:0 6
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:0
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:1
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:2
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:3
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:4
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x2b0c543a60: port info 1:5
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x2b0c543a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 11 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 2 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000007
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 5 flags:00000006
[D] spa.audioadapter [audioadapter.c:578 configure_format()] 0x2b0c543a60: configure format:
[D] spa.audioadapter [audioadapter.c:586 configure_format()]  audio/raw
[D] spa.audioadapter [audioadapter.c:586 configure_format()]            format : (Id) S16LE
[D] spa.audioadapter [audioadapter.c:586 configure_format()]              rate : (Int) 44100
[D] spa.audioadapter [audioadapter.c:586 configure_format()]          channels : (Int) 2
[D] spa.audioadapter [audioadapter.c:586 configure_format()]          position : (Array) < FL, FR >
[D] spa.test-source [test-source.c:604 impl_node_port_set_param()] 0x2b0c543010: set param 4
[D] spa.test-source [test-source.c:576 port_set_format()] 0x2b0c543010: set format on port 0 4
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x2b0c543a60: follower port info Output 0x2b0c5431c8 00000008 recalc:0
[D] spa.audioadapter [audioadapter.c:1461 follower_port_info()] param 4 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 3 flags:00000006
[D] spa.audioadapter [audioadapter.c:443 negotiate_buffers()] 0x2b0c543a60: n_buffers:0
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x2b0c543010: add listener 0x3fee749458
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x2b0c543a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x2b0c543a60: follower info Output
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000000
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x2b0c543a60: follower port info Output 0x2b0c5431c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000000
[D] spa.audioadapter [audioadapter.c:282 link_io()] 0x2b0c543a60: controls
[D] spa.audioadapter [audioadapter.c:299 link_io()] 0x2b0c543a60: set RateMatch on follower disabled -2 No such file or directory
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000005
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000006
[D] spa.audioadapter [audioadapter.c:782 reconfigure_mode()] 0x2b0c543a60: passthrough mode 1
[T] spa.audioadapter [audioadapter.c:1592 impl_node_add_listener()] 0x2b0c543a60: add listener 0x3fee749a98
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x2b0c543010: add listener 0x3fee749968
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x2b0c543a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x2b0c543a60: follower info Output
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x2b0c543a60: follower port info Output 0x2b0c5431c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x2b0c543a60: info full:1 change:00000000
[D] spa.audioconvert [audioconvert.c:1222 free_tmp()] free tmp 0
```

</details>

<a id="on-4"></a>

## 4. test-audioconvert.test · PASS

Convert audio between formats.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioconvert
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/riscv64-on-4.log.gz)

```text
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3fa45a5010: port config direction:0 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 0:0 position:UNK 0 0 0
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3fa45a5010: port config direction:1 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:0 position:UNK 0 0 0
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x3fa45a5010: add listener 0x3fdfad0e28
input 129, output 129
port 0 0 0x2af4004028
port 1 0 0x2af400c818
[D] spa.audioconvert [audioconvert.c:3137 impl_node_port_set_param()] 0x3fa45a5010: set param port 0.0 4
[D] spa.audioconvert [audioconvert.c:3036 port_set_format()] 0x3fa45a5010: 0:0 set format
[D] spa.audioconvert [audioconvert.c:3111 port_set_format()] 0x3fa45a5010: 0 4 1
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x3fa45a5010: add listener 0x3fdfad0e28
port 0 0 0x2af4004028
port 1 0 0x2af400c818
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3fa45a5010: port config direction:1 monitor:0 control:0 mode:3 1
port 1 0 (nil)
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:0 position:FL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:1 position:FR 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:2 position:FC 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:3 position:LFE 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:4 position:SL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:5 position:SR 1 0 0
port 1 0 0x2af400c818
port 1 1 0x2af4015008
port 1 2 0x2af401d7f8
port 1 3 0x2af4025fe8
port 1 4 0x2af402e7d8
port 1 5 0x2af4036fc8
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x3fa45a5010: add listener 0x3fdfad0e28
port 0 0 0x2af4004028
port 1 0 0x2af400c818
port 1 1 0x2af4015008
port 1 2 0x2af401d7f8
port 1 3 0x2af4025fe8
port 1 4 0x2af402e7d8
port 1 5 0x2af4036fc8
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3fa45a5010: port config direction:1 monitor:0 control:0 mode:3 6
port 1 0 (nil)
port 1 1 (nil)
port 1 2 (nil)
port 1 3 (nil)
port 1 4 (nil)
port 1 5 (nil)
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:0 position:FL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:1 position:FR 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:2 position:RL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x3fa45a5010: add port 1:3 position:RR 1 0 0
port 1 0 0x2af400c818
port 1 1 0x2af4015008
port 1 2 0x2af401d7f8
port 1 3 0x2af4025fe8
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x3fa45a5010: add listener 0x3fdfad0e28
port 0 0 0x2af4004028
port 1 0 0x2af400c818
port 1 1 0x2af4015008
port 1 2 0x2af401d7f8
port 1 3 0x2af4025fe8
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x3fa45a5010: port config direction:1 monitor:0 control:0 mode:2 4
port 1 0 (nil)
port 1 1 (nil)
port 1 2 (nil)
port 1 3 (nil)

[... output omitted ...]

[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x3fa45a5010: set io 1 on port 0:0 0x3fdfac4610
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x3fa45a5010: use buffers 1 on port 1:0
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x3fa45a5010: clear buffers 0x2af400c800 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x3fa45a5010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x3fa45a5010: set io 1 on port 1:0 0x3fdfac45e0
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x3fa45a5010: use buffers 1 on port 1:1
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x3fa45a5010: clear buffers 0x2af4014ff0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x3fa45a5010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x3fa45a5010: set io 1 on port 1:1 0x3fdfac45e8
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x3fa45a5010: use buffers 1 on port 1:2
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x3fa45a5010: clear buffers 0x2af401d7e0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x3fa45a5010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x3fa45a5010: set io 1 on port 1:2 0x3fdfac45f0
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x3fa45a5010: use buffers 1 on port 1:3
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x3fa45a5010: clear buffers 0x2af4025fd0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x3fa45a5010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x3fa45a5010: set io 1 on port 1:3 0x3fdfac45f8
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x3fa45a5010: use buffers 1 on port 1:4
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x3fa45a5010: clear buffers 0x2af402e7c0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x3fa45a5010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x3fa45a5010: set io 1 on port 1:4 0x3fdfac4600
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x3fa45a5010: use buffers 1 on port 1:5
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x3fa45a5010: clear buffers 0x2af4036fb0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x3fa45a5010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x3fa45a5010: set io 1 on port 1:5 0x3fdfac4608
[T] spa.audioconvert [audioconvert.c:3519 add_dst_remap_stage()] 0x3fa45a5010: stage 0
[T] spa.audioconvert [audioconvert.c:3579 add_src_convert_stage()] 0x3fa45a5010: stage 1
[T] spa.audioconvert [audioconvert.c:3668 add_channelmix_stage()] 0x3fa45a5010: stage 2
[D] spa.audioconvert [audioconvert.c:3791 recalc_stages()] got 3 processing stages
[D] spa.audioconvert [audioconvert.c:1222 free_tmp()] free tmp 32768
[D] spa.resample [resample-native.c:238 impl_native_free()] native 0x3fa45dbd70: free
```

</details>

<a id="on-5"></a>

## 5. test-channelmix.test · PASS

Mix audio channels.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-channelmix
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/riscv64-on-5.log.gz)

```text
[D][test-channelmix.c:46 test_mix()] start 1->2 (00000004 -> 00000018)
[D][channelmix-ops.c:796 channelmix_init()] selected channelmix_f32_1_2_c delay:0 options:00000000
[D][channelmix-ops.c:200 make_matrix()] src-mask:00000004 dst-mask:00000018 options:00000000
[D][channelmix-ops.c:237 make_matrix()] matching channels
[I][channelmix-ops.c:265 make_matrix()] unassigned downmix 00000001 00000006
[I][channelmix-ops.c:269 make_matrix()] assign MONO to STEREO (1.000000)
[I][channelmix-ops.c:505 make_matrix()] unassigned upmix 00000000 lfe:12000.000000
[I][channelmix-ops.c:661 make_matrix()]      MONO  
[I][channelmix-ops.c:663 make_matrix()] FL   1.000    1.000000
[I][channelmix-ops.c:663 make_matrix()] FR   1.000    1.000000
[D][channelmix-ops.c:699 impl_channelmix_set_volume()] volume:1.000000 mute:0 n_volumes:0
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 0 0: 1.000000
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 1 0: 1.000000
[D][channelmix-ops.c:751 impl_channelmix_set_volume()] flags:00000004
[D][test-channelmix.c:35 dump_matrix()] 0 0: 1.000000 <-> 1.000000
[D][test-channelmix.c:35 dump_matrix()] 1 0: 1.000000 <-> 1.000000
[D][test-channelmix.c:46 test_mix()] start 1->3 (00000004 -> 00000058)
[D][channelmix-ops.c:796 channelmix_init()] selected channelmix_f32_n_m_c delay:0 options:00000000
[D][channelmix-ops.c:200 make_matrix()] src-mask:00000004 dst-mask:00000058 options:00000000
[D][channelmix-ops.c:237 make_matrix()] matching channels
[I][channelmix-ops.c:265 make_matrix()] unassigned downmix 00000001 00000006
[I][channelmix-ops.c:269 make_matrix()] assign MONO to STEREO (1.000000)
[I][channelmix-ops.c:505 make_matrix()] unassigned upmix 00000000 lfe:12000.000000
[I][channelmix-ops.c:661 make_matrix()]      MONO  
[I][channelmix-ops.c:663 make_matrix()] FL   1.000    1.000000
[I][channelmix-ops.c:663 make_matrix()] FR   1.000    1.000000
[I][channelmix-ops.c:663 make_matrix()] LFE           0.000000
[D][channelmix-ops.c:699 impl_channelmix_set_volume()] volume:1.000000 mute:0 n_volumes:0
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 0 0: 1.000000
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 1 0: 1.000000
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 2 0: 0.000000
[D][channelmix-ops.c:751 impl_channelmix_set_volume()] flags:00000000
[D][test-channelmix.c:35 dump_matrix()] 0 0: 1.000000 <-> 1.000000
[D][test-channelmix.c:35 dump_matrix()] 1 0: 1.000000 <-> 1.000000
[D][test-channelmix.c:35 dump_matrix()] 2 0: 0.000000 <-> 0.000000
[D][test-channelmix.c:46 test_mix()] start 1->3 (00000004 -> 00000058)
[D][channelmix-ops.c:796 channelmix_init()] selected channelmix_f32_n_m_c delay:0 options:00000004
[D][channelmix-ops.c:200 make_matrix()] src-mask:00000004 dst-mask:00000058 options:00000004
[D][channelmix-ops.c:237 make_matrix()] matching channels
[I][channelmix-ops.c:265 make_matrix()] unassigned downmix 00000001 0000001e
[I][channelmix-ops.c:269 make_matrix()] assign MONO to STEREO (1.000000)
[I][channelmix-ops.c:505 make_matrix()] unassigned upmix 00000010 lfe:12000.000000
[I][channelmix-ops.c:546 make_matrix()] produce LFE from MONO (1.000000)
[I][channelmix-ops.c:661 make_matrix()]      MONO  
[I][channelmix-ops.c:663 make_matrix()] FL   1.000    1.000000
[I][channelmix-ops.c:663 make_matrix()] FR   1.000    1.000000
[I][channelmix-ops.c:663 make_matrix()] LFE  1.000    1.000000

[... output omitted ...]

[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 2: -0.362799
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 3: -0.277034
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 4: 0.302751
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 5: 0.079294
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 6: 0.424387
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 7: -0.012383
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 8: 0.262696
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 9: -0.189842
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 10: -0.107805
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 11: -0.098818
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 12: -0.225280
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 13: -0.259490
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 14: 0.075971
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 15: 0.002433
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 0: -0.191993
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 1: 0.150970
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 2: -0.049446
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 3: 0.358032
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 4: 0.048024
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 5: -0.075108
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 6: 0.178015
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 7: 0.333616
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 8: 0.383437
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 9: -0.253116
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 10: -0.081785
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 11: -0.114537
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 12: -0.471890
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 13: -0.031591
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 14: 0.120284
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 15: -0.297492
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 0: -0.481170
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 1: -0.488576
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 2: -0.430068
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 3: 0.308379
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 4: 0.201579
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 5: -0.437398
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 6: -0.088998
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 7: 0.185416
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 8: 0.329428
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 9: -0.296886
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 10: -0.425443
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 11: 0.225539
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 12: -0.076829
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 13: 0.429331
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 14: 0.422575
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 15: 0.105096
[D][channelmix-ops.c:751 impl_channelmix_set_volume()] flags:00000000
got CPU flags 1
```

</details>

<a id="on-6"></a>

## 6. test-fmt-ops.test · PASS

Check audio sample format conversions.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops
```

<details>
<summary>Command output · exit 0</summary>

```text
test test_f32_s8:
test test_f32d_s8:
test test_f32_s8d:
test test_f32d_s8d:
test test_s8_f32:
test test_s8d_f32:
test test_s8_f32d:
test test_s8d_f32d:
test test_f32_u8:
test test_f32d_u8:
test test_f32_u8d:
test test_f32d_u8d:
test test_u8_f32:
test test_u8d_f32:
test test_u8_f32d:
test test_u8d_f32d:
test test_f32_u16:
test test_f32d_u16:
test test_u16_f32d:
test test_u16_f32:
test test_f32_s16:
test test_f32d_s16:
test test_f32_s16d:
test test_f32d_s16d:
test test_f32_s16_rvv:
test test_f32d_s16d_rvv:
test test_f32d_s16_rvv:
test test_s16_f32d:
test test_s16d_f32:
test test_s16_f32:
test test_s16d_f32d:
test test_s16_f32d_rvv:
test test_f32_u32:
test test_f32d_u32:
test test_u32_f32d:
test test_u32_f32:
test test_f32_s32:
test test_f32d_s32:
test test_f32_s32d:
test test_f32d_s32d:
test test_f32d_s32_rvv:
test test_s32_f32d:
test test_s32d_f32:
test test_s32_f32:
test test_s32d_f32d:
test test_s32_f32d_rvv:
test test_f32_u24:
test test_f32d_u24:
test test_u24_f32d:
test test_u24_f32:
test test_f32_s24:
test test_f32d_s24:
test test_f32_s24d:
test test_f32d_s24d:
test test_s24_f32d:
test test_s24d_f32:
test test_s24_f32:
test test_s24d_f32d:
test test_f32_u24_32:
test test_f32d_u24_32:
test test_u24_32_f32d:
test test_u24_32_f32:
test test_f32_s24_32:
test test_f32d_s24_32:
test test_f32_s24_32d:
test test_f32d_s24_32d:
test test_s24_32_f32d:
test test_s24_32d_f32:
test test_s24_32_f32:
test test_s24_32d_f32d:
test test_f32_f64:
test test_f32d_f64:
test test_f32_f64d:
test test_f32d_f64d:
test test_f64_f32d:
test test_f64d_f32:
test test_f64_f32:
test test_f64d_f32d:
test test_lossless_s8:
test test_lossless_u8:
test test_lossless_s16:
test test_lossless_u16:
test test_lossless_s24:
test test_lossless_u24:
test test_lossless_s25_32_to_f32_to_s25_32:
test test_lossless_s25_32_to_s32_to_f32_to_s25_32:
test test_lossless_s25_32_to_s32_to_f32_to_s32_to_s25_32:
test test_lossless_s25_32_to_f32_to_s32_to_s25_32:
test test_lossless_s32:
test test_lossless_s32_lossless_subset:
test test_lossless_u32:
test noise conv_f32d_to_s8_noise_c:
test noise conv_f32d_to_s8_noise_c:
test noise conv_f32d_to_u8_noise_c:
test noise conv_f32d_to_u8_noise_c:
test noise conv_f32d_to_s16_noise_c:
test noise conv_f32d_to_s16_noise_c:
test noise conv_f32d_to_s24_noise_c:
test noise conv_f32d_to_s24_noise_c:
test noise conv_f32d_to_s32_noise_c:
test noise conv_f32d_to_s32_noise_c:
got CPU flags 1
```

</details>

<a id="on-7"></a>

## 7. test-peaks.test · PASS

Detect audio signal peaks.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-peaks
```

<details>
<summary>Command output · exit 0</summary>

```text
got CPU flags 1
c peaks min:-1.249062 max:1.244175
c peaks abs-max:1.249062
```

</details>

<a id="on-8"></a>

## 8. test-resample-delay.test · PASS

Check the delay introduced by resampling.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample-delay
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/riscv64-on-8.log.gz)

```text


-- test_find_delay

find_delay = 3.12345 (exact 3.1234)
find_delay = 3.12345 (exact 3.1234)


-- test_delay_copy (no prefill)

[I] spa.resample [resample-native.c:570 resample_native_init()] native 0x3fc2eba050: c:0.870000 q:4 w:0 in:48000 out:48000 gcd:48000 n_taps:56 n_phases:256 features:00000000:00000000
inp(512) = ...
out(485) = ...
inp(256) = -0.550196, -0.547245, -0.544245, -0.541196, -0.538099, -0.534953, -0.53176, -0.528519, -0.525232, -0.521898, -0.518518, -0.515093, -0.511622, -0.508107, -0.504548, -0.500945, -0.497298, -0.493609, -0.489877, -0.486103, -0.482288, -0.478431, -0.474534, -0.470597, -0.466621, -0.462605, -0.45855, -0.454458, -0.450327, -0.44616, -0.441955, -0.437715, -0.433439, -0.429128, -0.424782, -0.420402, -0.415988, -0.411541, -0.407061, -0.40255, -0.398006, -0.393432, -0.388827, -0.384192, -0.379528, -0.374834, -0.370112, -0.365363, -0.360585, -0.355781, -0.350951, -0.346095, -0.341214, -0.336308, -0.331378, -0.326424, -0.321447, -0.316448, -0.311427, -0.306384, -0.301321, -0.296237, -0.291134, -0.286011, -0.28087, -0.275711, -0.270534, -0.26534, -0.26013, -0.254904, -0.249663, -0.244407, -0.239137, -0.233853, -0.228556, -0.223247, -0.217926, -0.212593, -0.20725, -0.201897, -0.196533, -0.191161, -0.18578, -0.180391, -0.174995, -0.169592, -0.164182, -0.158767, -0.153346, -0.147922, -0.142492, -0.13706, -0.131624, -0.126186, -0.120746, -0.115305, -0.109862, -0.10442, -0.0989782, -0.0935373, -0.0880976, -0.0826601, -0.0772248, -0.0717927, -0.0663644, -0.06094, -0.0555205, -0.0501061, -0.0446976, -0.0392952, -0.0338998, -0.0285116, -0.0231315, -0.0177596, -0.0123968, -0.00704329, -0.0017, 0.00363303, 0.00895479, 0.0142653, 0.0195634, 0.0248493, 0.0301219, 0.0353811, 0.040626, 0.0458566, 0.0510718, 0.0562717, 0.0614553, 0.0666226, 0.0717729, 0.0769053, 0.08202, 0.087116, 0.0921932, 0.0972508, 0.102289, 0.107306, 0.112302, 0.117278, 0.122231, 0.127162, 0.132071, 0.136956, 0.141818, 0.146656, 0.151469, 0.156257, 0.161021, 0.165758, 0.170469, 0.175153, 0.179811, 0.184441, 0.189043, 0.193617, 0.198162, 0.202679, 0.207165, 0.211622, 0.216048, 0.220444, 0.224809, 0.229143, 0.233444, 0.237714, 0.241951, 0.246155, 0.250326, 0.254463, 0.258567, 0.262636, 0.26667, 0.27067, 0.274634, 0.278563, 0.282455, 0.286312, 0.290131, 0.293914, 0.29766, 0.301368, 0.305038, 0.308671, 0.312264, 0.315819, 0.319336, 0.322812, 0.32625, 0.329647, 0.333005, 0.336322, 0.339599, 0.342835, 0.34603, 0.349183, 0.352295, 0.355365, 0.358393, 0.361379, 0.364323, 0.367224, 0.370082, 0.372897, 0.375669, 0.378397, 0.381082, 0.383723, 0.38632, 0.388872, 0.391381, 0.393845, 0.396264, 0.398638, 0.400968, 0.403252, 0.405491, 0.407685, 0.409833, 0.411936, 0.413992, 0.416003, 0.417968, 0.419887, 0.421759, 0.423586, 0.425366, 0.427099, 0.428786, 0.430426, 0.43202, 0.433567, 0.435067, 0.43652, 0.437926, 0.439285, 0.440597, 0.441862, 0.44308, 0.444251, 0.445374, 0.44645, 0.44748, 0.448462, 0.449396, 0.450284, 0.451124, 0.451917, 0.452664, 0.453362, 0.454014, 0.454619, 0.455176, 0.455686, 0.45615, 0.456566, 


[... output omitted ...]


delay: expect = 28, got = 27.9999
[D] spa.resample [resample-native.c:238 impl_native_free()] native 0x3fc2eba050: free
```

</details>

<a id="on-9"></a>

## 9. test-resample.test · PASS

Check sample rate conversion.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/riscv64-on-9.log.gz)

```text
[I] spa.resample [resample-native.c:570 resample_native_init()] native 0x3fc5bab810: c:0.870000 q:4 w:0 in:44100 out:44100 gcd:44100 n_taps:56 n_phases:256 features:00000000:00000000
0 1 0.000000 0
1 1 0.000000 0
2 1 0.000000 0
3 1 0.000000 0
4 1 0.000000 0
5 1 0.000000 0
6 1 0.000000 0
7 1 0.000000 0
8 1 0.000000 0
9 1 0.000000 0
10 1 0.000000 0
11 1 0.000000 0
12 1 0.000000 0
13 1 0.000000 0
14 1 0.000000 0
15 1 0.000000 0
16 1 0.000000 0
17 1 0.000000 0
18 1 0.000000 0
19 1 0.000000 0
20 1 0.000000 0
21 1 0.000000 0
22 1 0.000000 0
23 1 0.000000 0
24 1 0.000000 0
25 1 0.000000 0
26 1 0.000000 0
27 1 0.000000 1
28 1 1.000000 1
29 1 2.000000 1
30 1 3.000000 1
31 1 4.000000 1
32 1 5.000000 1
33 1 6.000000 1
34 1 7.000000 1
35 1 8.000000 1
36 1 9.000000 1
37 1 10.000000 1
38 1 11.000000 1
39 1 12.000000 1
40 1 13.000000 1
41 1 14.000000 1
42 1 15.000000 1
43 1 16.000000 1
44 1 17.000000 1
45 1 18.000000 1
46 1 19.000000 1
47 1 20.000000 1
48 1 21.000000 1
49 1 22.000000 1
50 1 23.000000 1
51 1 24.000000 1
52 1 25.000000 1
53 1 26.000000 1
54 1 27.000000 1
55 1 28.000000 1
56 1 29.000000 1
57 1 30.000000 1
58 1 31.000000 1
59 1 32.000000 1
60 1 33.000000 1
61 1 34.000000 1
62 1 35.000000 1
63 1 36.000000 1
64 1 37.000000 1
65 1 38.000000 1
66 1 39.000000 1
67 1 40.000000 1
68 1 41.000000 1
69 1 42.000000 1
70 1 43.000000 1
71 1 44.000000 1
72 1 45.000000 1
73 1 46.000000 1
74 1 47.000000 1
75 1 48.000000 1
76 1 49.000000 1
77 1 50.000000 1
78 1 51.000000 1
79 1 52.000000 1
80 1 53.000000 1
81 1 54.000000 1
82 1 55.000000 1
83 1 56.000000 1
84 1 57.000000 1
85 1 58.000000 1
86 1 59.000000 1
87 1 60.000000 1
88 1 61.000000 1
89 1 62.000000 1
90 1 63.000000 1
91 1 64.000000 1
92 1 65.000000 1
93 1 66.000000 1
94 1 67.000000 1
95 1 68.000000 1
96 1 69.000000 1
97 1 70.000000 1
98 1 71.000000 1
99 1 72.000000 1
100 1 73.000000 1
101 1 74.000000 1
102 1 75.000000 1
103 1 76.000000 1
104 1 77.000000 1
105 1 78.000000 1
106 1 79.000000 1
107 1 80.000000 1
108 1 81.000000 1
109 1 82.000000 1
110 1 83.000000 1
111 1 84.000000 1
112 1 85.000000 1
113 1 86.000000 1
114 1 87.000000 1
115 1 88.000000 1
116 1 89.000000 1
117 1 90.000000 1
118 1 91.000000 1
119 1 92.000000 1
120 1 93.000000 1
121 1 94.000000 1
122 1 95.000000 1
123 1 96.000000 1
124 1 97.000000 1
125 1 98.000000 1
126 1 99.000000 1
127 1 100.000000 1
128 1 101.000000 1
129 1 102.000000 1
130 1 103.000000 1
131 1 104.000000 1
132 1 105.000000 1
133 1 106.000000 1
134 1 107.000000 1
135 1 108.000000 1
136 1 109.000000 1
137 1 110.000000 1
138 1 111.000000 1
139 1 112.000000 1
140 1 113.000000 1
141 1 114.000000 1
142 1 115.000000 1
143 1 116.000000 1
144 1 117.000000 1
145 1 118.000000 1
146 1 119.000000 1
147 1 120.000000 1
148 1 121.000000 1
149 1 122.000000 1
150 1 123.000000 1
151 1 124.000000 1
152 1 125.000000 1
153 1 126.000000 1
154 1 127.000000 1
155 1 128.000000 1
156 1 129.000000 1
157 1 130.000000 1
158 1 131.000000 1
159 1 132.000000 1
160 1 133.000000 1
161 1 134.000000 1
162 1 135.000000 1
163 1 136.000000 1
164 1 137.000000 1
165 1 138.000000 1
166 1 139.000000 1
167 1 140.000000 1
168 1 141.000000 1
169 1 142.000000 1
170 1 143.000000 1
171 1 144.000000 1
172 1 145.000000 1
173 1 146.000000 1
174 1 147.000000 1
175 1 148.000000 1
176 1 149.000000 1
177 1 150.000000 1
178 1 151.000000 1
179 1 152.000000 1
180 1 153.000000 1
181 1 154.000000 1
182 1 155.000000 1

[... output omitted ...]

335: 64 64 64 64 64
336: 64 64 64 64 64
337: 64 64 64 64 64
338: 64 64 64 64 64
339: 64 64 64 64 64
340: 64 64 64 64 64
341: 64 64 64 64 64
342: 64 64 64 64 64
343: 64 64 64 64 64
344: 64 64 64 64 64
345: 64 64 64 64 64
346: 64 64 64 64 64
347: 64 64 64 64 64
348: 64 64 64 64 64
349: 64 64 64 64 64
350: 64 64 64 64 64
351: 64 64 64 64 64
352: 64 64 64 64 64
353: 64 64 64 64 64
354: 64 64 64 64 64
355: 64 64 64 64 64
356: 64 64 64 64 64
357: 64 64 64 64 64
358: 64 64 64 64 64
359: 64 64 64 64 64
360: 64 64 64 64 64
361: 64 64 64 64 64
362: 64 64 64 64 64
363: 64 64 64 64 64
364: 64 64 64 64 64
365: 64 64 64 64 64
366: 64 64 64 64 64
367: 64 64 64 64 64
368: 64 64 64 64 64
369: 64 64 64 64 64
370: 64 64 64 64 64
371: 64 64 64 64 64
372: 64 64 64 64 64
373: 64 64 64 64 64
374: 64 64 64 64 64
375: 64 64 64 64 64
376: 64 64 64 64 64
377: 64 64 64 64 64
378: 64 64 64 64 64
379: 64 64 64 64 64
380: 64 64 64 64 64
381: 64 64 64 64 64
382: 64 64 64 64 64
383: 64 64 64 64 64
384: 64 64 64 64 64
385: 64 64 64 64 64
386: 64 64 64 64 64
387: 64 64 64 64 64
388: 64 64 64 64 64
389: 64 64 64 64 64
390: 64 64 64 64 64
391: 64 64 64 64 64
392: 64 64 64 64 64
393: 64 64 64 64 64
394: 64 64 64 64 64
395: 64 64 64 64 64
396: 64 64 64 64 64
397: 64 64 64 64 64
398: 64 64 64 64 64
399: 64 64 64 64 64
400: 64 64 64 64 64
401: 64 64 64 64 64
402: 64 64 64 64 64
403: 64 64 64 64 64
404: 64 64 64 64 64
405: 64 64 64 64 64
406: 64 64 64 64 64
407: 64 64 64 64 64
408: 64 64 64 64 64
409: 64 64 64 64 64
410: 64 64 64 64 64
411: 64 64 64 64 64
412: 64 64 64 64 64
413: 64 64 64 64 64
414: 64 64 64 64 64
415: 64 64 64 64 64
416: 64 64 64 64 64
417: 64 64 64 64 64
418: 64 64 64 64 64
419: 64 64 64 64 64
420: 64 64 64 64 64
421: 64 64 64 64 64
422: 64 64 64 64 64
423: 64 64 64 64 64
424: 64 64 64 64 64
425: 64 64 64 64 64
426: 64 64 64 64 64
427: 64 64 64 64 64
428: 64 64 64 64 64
429: 64 64 64 64 64
430: 64 64 64 64 64
431: 64 64 64 64 64
432: 64 64 64 64 64
433: 64 64 64 64 64
434: 64 64 64 64 64
435: 64 64 64 64 64
436: 64 64 64 64 64
437: 64 64 64 64 64
438: 64 64 64 64 64
439: 64 64 64 64 64
440: 64 64 64 64 64
441: 64 64 64 64 64
442: 64 64 64 64 64
443: 64 64 64 64 64
444: 64 64 64 64 64
445: 64 64 64 64 64
446: 64 64 64 64 64
447: 64 64 64 64 64
448: 64 64 64 64 64
449: 64 64 64 64 64
450: 64 64 64 64 64
451: 64 64 64 64 64
452: 64 64 64 64 64
453: 64 64 64 64 64
454: 64 64 64 64 64
455: 64 64 64 64 64
456: 64 64 64 64 64
457: 64 64 64 64 64
458: 64 64 64 64 64
459: 64 64 64 64 64
460: 64 64 64 64 64
461: 64 64 64 64 64
462: 64 64 64 64 64
463: 64 64 64 64 64
464: 64 64 64 64 64
465: 64 64 64 64 64
466: 64 64 64 64 64
467: 64 64 64 64 64
468: 64 64 64 64 64
469: 64 64 64 64 64
470: 64 64 64 64 64
471: 64 64 64 64 64
472: 64 64 64 64 64
473: 64 64 64 64 64
474: 64 64 64 64 64
475: 64 64 64 64 64
476: 64 64 64 64 64
477: 64 64 64 64 64
478: 64 64 64 64 64
479: 64 64 64 64 64
480: 64 64 64 64 64
481: 64 64 64 64 64
482: 64 64 64 64 64
483: 64 64 64 64 64
484: 64 64 64 64 64
485: 64 64 64 64 64
486: 64 64 64 64 64
487: 64 64 64 64 64
488: 64 64 64 64 64
489: 64 64 64 64 64
490: 64 64 64 64 64
491: 64 64 64 64 64
492: 64 64 64 64 64
493: 64 64 64 64 64
494: 64 64 64 64 64
495: 64 64 64 64 64
496: 64 64 64 64 64
497: 64 64 64 64 64
498: 64 64 64 64 64
499: 64 64 64 64 64
[D] spa.resample [resample-native.c:238 impl_native_free()] native 0x3fc5bab810: free
```

</details>

<a id="on-10"></a>

## 10. benchmark-mix-ops.test · PASS

Measure audio mixing performance.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops
```

<details>
<summary>Command output · exit 0</summary>

```text
114285714    	test_f32                         c 	 samples 0, src 1
160000000    	test_f32                         c 	 samples 0, src 2
171232876    	test_f32                         c 	 samples 0, src 4
171526586    	test_f32                         c 	 samples 0, src 6
171232876    	test_f32                         c 	 samples 0, src 8
160000000    	test_f32                         c 	 samples 0, src 11
141242937    	test_f32                         c 	 samples 1, src 1
92336103     	test_f32                         c 	 samples 1, src 2
74962518     	test_f32                         c 	 samples 1, src 4
59988002     	test_f32                         c 	 samples 1, src 6
58548009     	test_f32                         c 	 samples 1, src 8
53333333     	test_f32                         c 	 samples 1, src 11
5955571      	test_f32                         c 	 samples 12, src 11
5769674      	test_f32                         c 	 samples 16, src 8
5195075      	test_f32                         c 	 samples 22, src 6
4642525      	test_f32                         c 	 samples 32, src 4
1633880      	test_f32                         c 	 samples 47, src 11
3292397      	test_f32                         c 	 samples 64, src 2
1509502      	test_f32                         c 	 samples 65, src 8
1359859      	test_f32                         c 	 samples 86, src 6
24491795     	test_f32                         c 	 samples 128, src 1
1124176      	test_f32                         c 	 samples 129, src 4
847802       	test_f32                         c 	 samples 257, src 2
187159       	test_f32                         c 	 samples 373, src 11
80528        	test_f32                         c 	 samples 512, src 8
5868200      	test_f32                         c 	 samples 513, src 1
99060        	test_f32                         c 	 samples 683, src 6
67194        	test_f32                         c 	 samples 1024, src 4
87628        	test_f32                         c 	 samples 2048, src 2
800313       	test_f32                         c 	 samples 4096, src 1
119904076    	test_f64                         c 	 samples 0, src 1
150150150    	test_f64                         c 	 samples 0, src 2
150150150    	test_f64                         c 	 samples 0, src 4
149925037    	test_f64                         c 	 samples 0, src 6
150150150    	test_f64                         c 	 samples 0, src 8
149925037    	test_f64                         c 	 samples 0, src 11
160000000    	test_f64                         c 	 samples 1, src 1
85763293     	test_f64                         c 	 samples 1, src 2
75018754     	test_f64                         c 	 samples 1, src 4
63171193     	test_f64                         c 	 samples 1, src 6
57142857     	test_f64                         c 	 samples 1, src 8
50000000     	test_f64                         c 	 samples 1, src 11
5634120      	test_f64                         c 	 samples 12, src 11
5369704      	test_f64                         c 	 samples 16, src 8
5085176      	test_f64                         c 	 samples 22, src 6
4316670      	test_f64                         c 	 samples 32, src 4
1634948      	test_f64                         c 	 samples 47, src 11
3306003      	test_f64                         c 	 samples 64, src 2
1509525      	test_f64                         c 	 samples 65, src 8
1328232      	test_f64                         c 	 samples 86, src 6
12245897     	test_f64                         c 	 samples 128, src 1
1123128      	test_f64                         c 	 samples 129, src 4
851114       	test_f64                         c 	 samples 257, src 2
175770       	test_f64                         c 	 samples 373, src 11
84741        	test_f64                         c 	 samples 512, src 8
2800649      	test_f64                         c 	 samples 513, src 1
100918       	test_f64                         c 	 samples 683, src 6
63251        	test_f64                         c 	 samples 1024, src 4
91941        	test_f64                         c 	 samples 2048, src 2
378630       	test_f64                         c 	 samples 4096, src 1
133333333    	test_s16                         c 	 samples 0, src 1
149925037    	test_s16                         c 	 samples 0, src 2
171232876    	test_s16                         c 	 samples 0, src 4
171526586    	test_s16                         c 	 samples 0, src 6
171526586    	test_s16                         c 	 samples 0, src 8
171526586    	test_s16                         c 	 samples 0, src 11
141043723    	test_s16                         c 	 samples 1, src 1
50000000     	test_s16                         c 	 samples 1, src 2
51072522     	test_s16                         c 	 samples 1, src 4
36927621     	test_s16                         c 	 samples 1, src 6
36363636     	test_s16                         c 	 samples 1, src 8
28571428     	test_s16                         c 	 samples 1, src 11
2600374      	test_s16                         c 	 samples 12, src 11
2637478      	test_s16                         c 	 samples 16, src 8
1720518      	test_s16                         c 	 samples 22, src 6
2056682      	test_s16                         c 	 samples 32, src 4
678002       	test_s16                         c 	 samples 47, src 11
743538       	test_s16                         c 	 samples 64, src 2
649388       	test_s16                         c 	 samples 65, src 8
491629       	test_s16                         c 	 samples 86, src 6
46168051     	test_s16                         c 	 samples 128, src 1
498780       	test_s16                         c 	 samples 129, src 4
185410       	test_s16                         c 	 samples 257, src 2
78050        	test_s16                         c 	 samples 373, src 11
25301        	test_s16                         c 	 samples 512, src 8
11215791     	test_s16                         c 	 samples 513, src 1
24227        	test_s16                         c 	 samples 683, src 6
19856        	test_s16                         c 	 samples 1024, src 4
13294        	test_s16                         c 	 samples 2048, src 2
1412668      	test_s16                         c 	 samples 4096, src 1
109051254    	test_s24                         c 	 samples 0, src 1
171526586    	test_s24                         c 	 samples 0, src 2
184501845    	test_s24                         c 	 samples 0, src 4
184501845    	test_s24                         c 	 samples 0, src 6
184842883    	test_s24                         c 	 samples 0, src 8
184842883    	test_s24                         c 	 samples 0, src 11
141242937    	test_s24                         c 	 samples 1, src 1
18321729     	test_s24                         c 	 samples 1, src 2
26968716     	test_s24                         c 	 samples 1, src 4
16326530     	test_s24                         c 	 samples 1, src 6
16326530     	test_s24                         c 	 samples 1, src 8
11650937     	test_s24                         c 	 samples 1, src 11
1019170      	test_s24                         c 	 samples 12, src 11
1094451      	test_s24                         c 	 samples 16, src 8
796590       	test_s24                         c 	 samples 22, src 6
951683       	test_s24                         c 	 samples 32, src 4
260743       	test_s24                         c 	 samples 47, src 11
317773       	test_s24                         c 	 samples 64, src 2
269982       	test_s24                         c 	 samples 65, src 8
204197       	test_s24                         c 	 samples 86, src 6
32435939     	test_s24                         c 	 samples 128, src 1
233158       	test_s24                         c 	 samples 129, src 4
79152        	test_s24                         c 	 samples 257, src 2
31725        	test_s24                         c 	 samples 373, src 11
15419        	test_s24                         c 	 samples 512, src 8
8136034      	test_s24                         c 	 samples 513, src 1
14089        	test_s24                         c 	 samples 683, src 6
10918        	test_s24                         c 	 samples 1024, src 4
5134         	test_s24                         c 	 samples 2048, src 2
1013993      	test_s24                         c 	 samples 4096, src 1
92336103     	test_s24_32                      c 	 samples 0, src 1
171526586    	test_s24_32                      c 	 samples 0, src 2
184501845    	test_s24_32                      c 	 samples 0, src 4
184842883    	test_s24_32                      c 	 samples 0, src 6
171526586    	test_s24_32                      c 	 samples 0, src 8
184501845    	test_s24_32                      c 	 samples 0, src 11
149925037    	test_s24_32                      c 	 samples 1, src 1
51072522     	test_s24_32                      c 	 samples 1, src 2
51072522     	test_s24_32                      c 	 samples 1, src 4
35816618     	test_s24_32                      c 	 samples 1, src 6
36363636     	test_s24_32                      c 	 samples 1, src 8
28918449     	test_s24_32                      c 	 samples 1, src 11
2663825      	test_s24_32                      c 	 samples 12, src 11
2657948      	test_s24_32                      c 	 samples 16, src 8
1935583      	test_s24_32                      c 	 samples 22, src 6
2030580      	test_s24_32                      c 	 samples 32, src 4
683214       	test_s24_32                      c 	 samples 47, src 11
750750       	test_s24_32                      c 	 samples 64, src 2
656491       	test_s24_32                      c 	 samples 65, src 8
496921       	test_s24_32                      c 	 samples 86, src 6
24491795     	test_s24_32                      c 	 samples 128, src 1
504233       	test_s24_32                      c 	 samples 129, src 4
186941       	test_s24_32                      c 	 samples 257, src 2
72286        	test_s24_32                      c 	 samples 373, src 11
25522        	test_s24_32                      c 	 samples 512, src 8
5687635      	test_s24_32                      c 	 samples 513, src 1
24359        	test_s24_32                      c 	 samples 683, src 6
20124        	test_s24_32                      c 	 samples 1024, src 4
13386        	test_s24_32                      c 	 samples 2048, src 2
800576       	test_s24_32                      c 	 samples 4096, src 1
109051254    	test_s32                         c 	 samples 0, src 1
160000000    	test_s32                         c 	 samples 0, src 2
171526586    	test_s32                         c 	 samples 0, src 4
171526586    	test_s32                         c 	 samples 0, src 6
160000000    	test_s32                         c 	 samples 0, src 8
171526586    	test_s32                         c 	 samples 0, src 11
141242937    	test_s32                         c 	 samples 1, src 1
50000000     	test_s32                         c 	 samples 1, src 2
51046452     	test_s32                         c 	 samples 1, src 4
35298270     	test_s32                         c 	 samples 1, src 6
35285815     	test_s32                         c 	 samples 1, src 8
27270248     	test_s32                         c 	 samples 1, src 11
2550630      	test_s32                         c 	 samples 12, src 11
2558788      	test_s32                         c 	 samples 16, src 8
1860568      	test_s32                         c 	 samples 22, src 6
1941860      	test_s32                         c 	 samples 32, src 4
654167       	test_s32                         c 	 samples 47, src 11
726432       	test_s32                         c 	 samples 64, src 2
631281       	test_s32                         c 	 samples 65, src 8
477828       	test_s32                         c 	 samples 86, src 6
24491795     	test_s32                         c 	 samples 128, src 1
478114       	test_s32                         c 	 samples 129, src 4
179664       	test_s32                         c 	 samples 257, src 2
68777        	test_s32                         c 	 samples 373, src 11
25242        	test_s32                         c 	 samples 512, src 8
5911563      	test_s32                         c 	 samples 513, src 1
23966        	test_s32                         c 	 samples 683, src 6
19412        	test_s32                         c 	 samples 1024, src 4
12768        	test_s32                         c 	 samples 2048, src 2
754051       	test_s32                         c 	 samples 4096, src 1
25806451     	test_s8                          c 	 samples 0, src 1
149925037    	test_s8                          c 	 samples 0, src 2
149925037    	test_s8                          c 	 samples 0, src 4
160000000    	test_s8                          c 	 samples 0, src 6
149925037    	test_s8                          c 	 samples 0, src 8
160000000    	test_s8                          c 	 samples 0, src 11
15484670     	test_s8                          c 	 samples 1, src 1
39354584     	test_s8                          c 	 samples 1, src 2
51072522     	test_s8                          c 	 samples 1, src 4
35816618     	test_s8                          c 	 samples 1, src 6
36363636     	test_s8                          c 	 samples 1, src 8
28579594     	test_s8                          c 	 samples 1, src 11
2652027      	test_s8                          c 	 samples 12, src 11
2631717      	test_s8                          c 	 samples 16, src 8
1917030      	test_s8                          c 	 samples 22, src 6
1970559      	test_s8                          c 	 samples 32, src 4
682244       	test_s8                          c 	 samples 47, src 11
735110       	test_s8                          c 	 samples 64, src 2
649916       	test_s8                          c 	 samples 65, src 8
492033       	test_s8                          c 	 samples 86, src 6
68587105     	test_s8                          c 	 samples 128, src 1
498780       	test_s8                          c 	 samples 129, src 4
185381       	test_s8                          c 	 samples 257, src 2
81432        	test_s8                          c 	 samples 373, src 11
25214        	test_s8                          c 	 samples 512, src 8
22021581     	test_s8                          c 	 samples 513, src 1
24210        	test_s8                          c 	 samples 683, src 6
20015        	test_s8                          c 	 samples 1024, src 4
13380        	test_s8                          c 	 samples 2048, src 2
2556041      	test_s8                          c 	 samples 4096, src 1
114285714    	test_u24                         c 	 samples 0, src 1
184842883    	test_u24                         c 	 samples 0, src 2
200000000    	test_u24                         c 	 samples 0, src 4
184501845    	test_u24                         c 	 samples 0, src 6
200000000    	test_u24                         c 	 samples 0, src 8
200000000    	test_u24                         c 	 samples 0, src 11
149925037    	test_u24                         c 	 samples 1, src 1
25265285     	test_u24                         c 	 samples 1, src 2
26666666     	test_u24                         c 	 samples 1, src 4
16108247     	test_u24                         c 	 samples 1, src 6
16108247     	test_u24                         c 	 samples 1, src 8
11539349     	test_u24                         c 	 samples 1, src 11
1011009      	test_u24                         c 	 samples 12, src 11
1077737      	test_u24                         c 	 samples 16, src 8
784362       	test_u24                         c 	 samples 22, src 6
943823       	test_u24                         c 	 samples 32, src 4
258551       	test_u24                         c 	 samples 47, src 11
316223       	test_u24                         c 	 samples 64, src 2
265766       	test_u24                         c 	 samples 65, src 8
200982       	test_u24                         c 	 samples 86, src 6
32435939     	test_u24                         c 	 samples 128, src 1
234640       	test_u24                         c 	 samples 129, src 4
78517        	test_u24                         c 	 samples 257, src 2
31473        	test_u24                         c 	 samples 373, src 11
15293        	test_u24                         c 	 samples 512, src 8
7843137      	test_u24                         c 	 samples 513, src 1
13959        	test_u24                         c 	 samples 683, src 6
10923        	test_u24                         c 	 samples 1024, src 4
5081         	test_u24                         c 	 samples 2048, src 2
1054085      	test_u24                         c 	 samples 4096, src 1
126262626    	test_u24_32                      c 	 samples 0, src 1
184501845    	test_u24_32                      c 	 samples 0, src 2
200000000    	test_u24_32                      c 	 samples 0, src 4
200000000    	test_u24_32                      c 	 samples 0, src 6
200000000    	test_u24_32                      c 	 samples 0, src 8
200000000    	test_u24_32                      c 	 samples 0, src 11
160000000    	test_u24_32                      c 	 samples 1, src 1
36927621     	test_u24_32                      c 	 samples 1, src 2
50000000     	test_u24_32                      c 	 samples 1, src 4
35285815     	test_u24_32                      c 	 samples 1, src 6
35816618     	test_u24_32                      c 	 samples 1, src 8
27586206     	test_u24_32                      c 	 samples 1, src 11
2628880      	test_u24_32                      c 	 samples 12, src 11
2660919      	test_u24_32                      c 	 samples 16, src 8
1940278      	test_u24_32                      c 	 samples 22, src 6
1977066      	test_u24_32                      c 	 samples 32, src 4
675333       	test_u24_32                      c 	 samples 47, src 11
992201       	test_u24_32                      c 	 samples 64, src 2
658475       	test_u24_32                      c 	 samples 65, src 8
498574       	test_u24_32                      c 	 samples 86, src 6
24003840     	test_u24_32                      c 	 samples 128, src 1
491729       	test_u24_32                      c 	 samples 129, src 4
247462       	test_u24_32                      c 	 samples 257, src 2
71519        	test_u24_32                      c 	 samples 373, src 11
25578        	test_u24_32                      c 	 samples 512, src 8
5797437      	test_u24_32                      c 	 samples 513, src 1
24359        	test_u24_32                      c 	 samples 683, src 6
19797        	test_u24_32                      c 	 samples 1024, src 4
14509        	test_u24_32                      c 	 samples 2048, src 2
802188       	test_u24_32                      c 	 samples 4096, src 1
114285714    	test_u32                         c 	 samples 0, src 1
171232876    	test_u32                         c 	 samples 0, src 2
184842883    	test_u32                         c 	 samples 0, src 4
171526586    	test_u32                         c 	 samples 0, src 6
184842883    	test_u32                         c 	 samples 0, src 8
171526586    	test_u32                         c 	 samples 0, src 11
150150150    	test_u32                         c 	 samples 1, src 1
46168051     	test_u32                         c 	 samples 1, src 2
48007681     	test_u32                         c 	 samples 1, src 4
33806626     	test_u32                         c 	 samples 1, src 6
34281796     	test_u32                         c 	 samples 1, src 8
26666666     	test_u32                         c 	 samples 1, src 11
2484595      	test_u32                         c 	 samples 12, src 11
2489729      	test_u32                         c 	 samples 16, src 8
1814157      	test_u32                         c 	 samples 22, src 6
1849078      	test_u32                         c 	 samples 32, src 4
640890       	test_u32                         c 	 samples 47, src 11
580585       	test_u32                         c 	 samples 64, src 2
606707       	test_u32                         c 	 samples 65, src 8
459092       	test_u32                         c 	 samples 86, src 6
24485798     	test_u32                         c 	 samples 128, src 1
459092       	test_u32                         c 	 samples 129, src 4
174289       	test_u32                         c 	 samples 257, src 2
67867        	test_u32                         c 	 samples 373, src 11
24895        	test_u32                         c 	 samples 512, src 8
5854115      	test_u32                         c 	 samples 513, src 1
23560        	test_u32                         c 	 samples 683, src 6
19177        	test_u32                         c 	 samples 1024, src 4
12543        	test_u32                         c 	 samples 2048, src 2
800313       	test_u32                         c 	 samples 4096, src 1
120048019    	test_u8                          c 	 samples 0, src 1
114416475    	test_u8                          c 	 samples 0, src 1
171526586    	test_u8                          c 	 samples 0, src 2
171232876    	test_u8                          c 	 samples 0, src 2
184501845    	test_u8                          c 	 samples 0, src 4
184501845    	test_u8                          c 	 samples 0, src 4
200000000    	test_u8                          c 	 samples 0, src 6
171526586    	test_u8                          c 	 samples 0, src 6
200000000    	test_u8                          c 	 samples 0, src 8
171526586    	test_u8                          c 	 samples 0, src 8
200000000    	test_u8                          c 	 samples 0, src 11
184842883    	test_u8                          c 	 samples 0, src 11
160000000    	test_u8                          c 	 samples 1, src 1
150150150    	test_u8                          c 	 samples 1, src 1
48007681     	test_u8                          c 	 samples 1, src 2
31575623     	test_u8                          c 	 samples 1, src 2
53333333     	test_u8                          c 	 samples 1, src 4
50000000     	test_u8                          c 	 samples 1, src 4
36927621     	test_u8                          c 	 samples 1, src 6
35816618     	test_u8                          c 	 samples 1, src 6
37495313     	test_u8                          c 	 samples 1, src 8
36376864     	test_u8                          c 	 samples 1, src 8
28918449     	test_u8                          c 	 samples 1, src 11
27593818     	test_u8                          c 	 samples 1, src 11
2721236      	test_u8                          c 	 samples 12, src 11
2625912      	test_u8                          c 	 samples 12, src 11
2755655      	test_u8                          c 	 samples 16, src 8
2606066      	test_u8                          c 	 samples 16, src 8
2008475      	test_u8                          c 	 samples 22, src 6
1894369      	test_u8                          c 	 samples 22, src 6
2083463      	test_u8                          c 	 samples 32, src 4
1970559      	test_u8                          c 	 samples 32, src 4
695894       	test_u8                          c 	 samples 47, src 11
672684       	test_u8                          c 	 samples 47, src 11
1044899      	test_u8                          c 	 samples 64, src 2
735337       	test_u8                          c 	 samples 64, src 2
681858       	test_u8                          c 	 samples 65, src 8
641062       	test_u8                          c 	 samples 65, src 8
516049       	test_u8                          c 	 samples 86, src 6
485170       	test_u8                          c 	 samples 86, src 6
82781456     	test_u8                          c 	 samples 128, src 1
46146746     	test_u8                          c 	 samples 128, src 1
517271       	test_u8                          c 	 samples 129, src 4
477924       	test_u8                          c 	 samples 129, src 4
256644       	test_u8                          c 	 samples 257, src 2
179758       	test_u8                          c 	 samples 257, src 2
82143        	test_u8                          c 	 samples 373, src 11
80202        	test_u8                          c 	 samples 373, src 11
25687        	test_u8                          c 	 samples 512, src 8
25108        	test_u8                          c 	 samples 512, src 8
23764258     	test_u8                          c 	 samples 513, src 1
11650937     	test_u8                          c 	 samples 513, src 1
24838        	test_u8                          c 	 samples 683, src 6
24090        	test_u8                          c 	 samples 683, src 6
20252        	test_u8                          c 	 samples 1024, src 4
19747        	test_u8                          c 	 samples 1024, src 4
14763        	test_u8                          c 	 samples 2048, src 2
13050        	test_u8                          c 	 samples 2048, src 2
2837040      	test_u8                          c 	 samples 4096, src 1
1538556      	test_u8                          c 	 samples 4096, src 1
got get CPU flags 1
```

</details>

<a id="on-11"></a>

## 11. test-mix-ops.test · PASS

Check audio mixing operations.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audiomixer/test-mix-ops
```

<details>
<summary>Command output · exit 0</summary>

```text
test_s8_0
test_s8_1
test_s8_4
test_u8_0
test_u8_1
test_u8_4
test_s16_0
test_s16_1
test_s16_4
test_u16_0
test_u16_1
test_u16_4
test_s24_0
test_s24_1
test_s24_4
test_u24_0
test_u24_1
test_u24_4
test_s32_0
test_s32_1
test_s32_4
test_u32_0
test_u32_1
test_u32_4
test_s24_32_0
test_s24_32_1
test_s24_32_4
test_u24_32_0
test_u24_32_1
test_u24_32_4
test_f32_0
test_f32_1
test_f32_4
test_f64_0
test_f64_1
test_f64_4
got get CPU flags 1
```

</details>

<a id="on-12"></a>

## 12. test-mixer-ump-sort.test · PASS

Check Universal MIDI Packet ordering in the mixer.

```sh
/usr/libexec/installed-tests/pipewire-0.3/control/test-mixer-ump-sort
```

<details>
<summary>Command output · exit 0</summary>

```text
Running mixer UMP sort tests...
test_ump_event_sort_offset_priority: PASS
test_ump_event_sort_same_offset_different_channels: PASS
test_ump_event_sort_priority_controller_vs_note: PASS
test_event_compare_priority_table: PASS
All tests passed!
```

</details>

<a id="on-13"></a>

## 13. pw-test-cpp.test · PASS

Exercise the C++ interface.

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-cpp
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-14"></a>

## 14. pw-test-endpoint.test · PASS

Exercise PipeWire endpoints.

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-endpoint
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-15"></a>

## 15. pw-test-filter.test · PASS

Exercise stream filters.

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-filter
```

<details>
<summary>Command output · exit 0</summary>

```text
state unconnected
wait connect
state connecting
sync 1073741830
object: id:0 type:PipeWire:Interface:Core/4
object: id:2 type:PipeWire:Interface:SecurityContext/3
object: id:1 type:PipeWire:Interface:Module/3
object: id:3 type:PipeWire:Interface:Module/3
object: id:4 type:PipeWire:Interface:Factory/3
object: id:5 type:PipeWire:Interface:Module/3
object: id:6 type:PipeWire:Interface:Factory/3
object: id:7 type:PipeWire:Interface:Module/3
object: id:8 type:PipeWire:Interface:Factory/3
object: id:9 type:PipeWire:Interface:Module/3
object: id:10 type:PipeWire:Interface:Factory/3
object: id:11 type:PipeWire:Interface:Module/3
object: id:12 type:PipeWire:Interface:Factory/3
object: id:13 type:PipeWire:Interface:Factory/3
object: id:14 type:PipeWire:Interface:Factory/3
object: id:15 type:PipeWire:Interface:Factory/3
object: id:16 type:PipeWire:Interface:Factory/3
object: id:17 type:PipeWire:Interface:Factory/3
object: id:18 type:PipeWire:Interface:Metadata/3
object: id:19 type:PipeWire:Interface:Client/3
done 1073741830
state connecting
sync 1073741832
object: id:20 type:PipeWire:Interface:Node/3
done 1073741832
state paused
add port
wait port
sync 1073741835
object: id:21 type:PipeWire:Interface:Port/3
done 1073741835
port added
remove port
sync 1073741837
object: id:21
done 1073741837
destroy
```

</details>

<a id="on-16"></a>

## 16. pw-test-interfaces.test · PASS

Check PipeWire interfaces.

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-interfaces
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-17"></a>

## 17. pw-test-pipewire-alsa-stress.test · BLOCKED

Stress the PipeWire ALSA interface.

Not run. ALSA stress requires a real ALSA card. /dev/snd is absent.

<a id="on-18"></a>

## 18. pw-test-protocol-native.test · PASS

Check the native PipeWire protocol.

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-protocol-native
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-19"></a>

## 19. pw-test-security-context.test · PASS

Exercise security contexts.

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-security-context
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-20"></a>

## 20. pw-test-stream.test · PASS

Exercise PipeWire streams.

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-stream
```

<details>
<summary>Command output · exit 0</summary>

```text
40
64
```

</details>

<a id="on-21"></a>

## 21. spa-benchmark-aec.test · FAIL

The benchmark failed because the SPEC explicitly disables WebRTC echo cancellation with `-Decho-cancel-webrtc=disabled`. As a result, `libspa-aec-webrtc.so` is not installed.

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-aec
```

<details>
<summary>Command output · exit 254</summary>

```text
can't load /usr/lib64/spa-0.2/aec/libspa-aec-webrtc.so: /usr/lib64/spa-0.2/aec/libspa-aec-webrtc.so: cannot open shared object file: No such file or directory
```

</details>

The WebRTC AEC plug-in could not be loaded.

<a id="on-22"></a>

## 22. spa-benchmark-dict.test · PASS

Measure dictionary operations.

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-dict
```

<details>
<summary>Command output · exit 0</summary>

```text
10 elapsed 16180407 count 100000 = 6180314/sec
10 sort elapsed 73371
10 elapsed 11474051 count 100000 = 8715317/sec 1.400597 speedup
20 elapsed 26280453 count 100000 = 3805109/sec
20 sort elapsed 12333
20 elapsed 13414398 count 100000 = 7454676/sec 1.956880 speedup
50 elapsed 54173856 count 100000 = 1845908/sec
50 sort elapsed 18873
50 elapsed 16300524 count 100000 = 6134772/sec 3.318997 speedup
100 elapsed 104139285 count 100000 = 960252/sec
100 sort elapsed 69788
100 elapsed 18499524 count 100000 = 5405544/sec 5.606504 speedup
1000 elapsed 730055520 count 100000 = 136975/sec
1000 sort elapsed 362271
1000 elapsed 24588717 count 100000 = 4066905/sec 29.252452 speedup
```

</details>

<a id="on-23"></a>

## 23. spa-benchmark-pod.test · PASS

Measure SPA object operations.

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-pod
```

<details>
<summary>Command output · exit 0</summary>

```text
test_builder() : elapsed 1000000144 count 5862944 = 5862943/sec
test_builder2() : elapsed 1000000146 count 2361112 = 2361111/sec
test_parse() : elapsed 1000000064 count 7471924 = 7471923/sec
test_parser() : elapsed 1000000107 count 5523563 = 5523562/sec
```

</details>

<a id="on-24"></a>

## 24. spa-stress-ringbuffer.test · PASS

Stress ring buffer operations.

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-stress-ringbuffer
```

<details>
<summary>Command output · exit 0</summary>

```text
starting ringbuffer stress test
buffer size (bytes): 8192
array size (bytes): 252
reader started on cpu: 6
writer started on cpu: 0
read 1004005296, written 1004012604
```

</details>

<a id="on-25"></a>

## 25. audio-capture · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-26"></a>

## 26. audio-dsp-filter · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-27"></a>

## 27. audio-dsp-sink · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-28"></a>

## 28. audio-dsp-sink2 · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-29"></a>

## 29. audio-dsp-src · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-30"></a>

## 30. audio-src · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-31"></a>

## 31. audio-src-ring · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-32"></a>

## 32. audio-src-ring2 · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-33"></a>

## 33. bluez-session · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-34"></a>

## 34. export-sink · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-35"></a>

## 35. export-source · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-36"></a>

## 36. export-spa · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-37"></a>

## 37. export-spa-device · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-38"></a>

## 38. gmain · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-39"></a>

## 39. internal · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-40"></a>

## 40. ump-source · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-41"></a>

## 41. video-dsp-play · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-42"></a>

## 42. local-v4l2 · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-43"></a>

## 43. midi-src · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-44"></a>

## 44. adapter-control · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-45"></a>

## 45. example-control · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-46"></a>

## 46. local-v4l2 · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-47"></a>

## 47. local-videotestsrc · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-48"></a>

## 48. video-dsp-play · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-49"></a>

## 49. video-dsp-src · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-50"></a>

## 50. video-play · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-51"></a>

## 51. video-play-fixate · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-52"></a>

## 52. video-play-pull · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-53"></a>

## 53. video-play-reneg · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-54"></a>

## 54. video-play-sync · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-55"></a>

## 55. video-src · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-56"></a>

## 56. video-src-alloc · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-57"></a>

## 57. video-src-fixate · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-58"></a>

## 58. video-src-reneg · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="on-59"></a>

## 59. video-src-sync · BLOCKED

Not run. Requires a configured PipeWire graph and a media peer.

<a id="command-1"></a><a id="command-10"></a><a id="command-11"></a><a id="command-12"></a><a id="command-13"></a><a id="command-14"></a><a id="command-15"></a><a id="command-16"></a><a id="command-17"></a><a id="command-18"></a><a id="command-19"></a><a id="command-2"></a><a id="command-20"></a><a id="command-21"></a><a id="command-22"></a><a id="command-23"></a><a id="command-3"></a><a id="command-4"></a><a id="command-5"></a><a id="command-6"></a><a id="command-7"></a><a id="command-8"></a><a id="command-9"></a>
