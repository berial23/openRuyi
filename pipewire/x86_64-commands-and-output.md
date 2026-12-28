# pipewire · x86_64 · Record some test commands, actual outputs and results

**Installed tests** · With `-Dinstalled_tests=enabled`, PipeWire installs the test programs, benchmarks, examples and test descriptors.

| Arch | `%bcond tests` | Entries | Passed | Skipped | Failed | Blocked |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 59 | 22 | 0 | 1 | 36 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 59 | 22 | 0 | 1 | 36 |

The AEC benchmark failed because the build disables WebRTC echo cancellation. On each architecture, 35 tests required a configured PipeWire graph and a media peer. The ALSA stress test lacked an isolated capture environment on x86_64 and an ALSA device on riscv64.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

<a id="on-1"></a>

## 1. benchmark-fmt-ops.test · PASS

Measure audio sample format conversion speed.

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops
```

<details>
<summary>Command output · exit 0</summary>

```text
465116279    	test_16_to_16d                   c 	 samples 0, channels 1
523560209    	test_16_to_16d                   c 	 samples 0, channels 2
602409638    	test_16_to_16d                   c 	 samples 0, channels 4
609756097    	test_16_to_16d                   c 	 samples 0, channels 6
606060606    	test_16_to_16d                   c 	 samples 0, channels 8
602409638    	test_16_to_16d                   c 	 samples 0, channels 11
446428571    	test_16_to_16d                   c 	 samples 1, channels 1
378787878    	test_16_to_16d                   c 	 samples 1, channels 2
260416666    	test_16_to_16d                   c 	 samples 1, channels 4
169779286    	test_16_to_16d                   c 	 samples 1, channels 6
196463654    	test_16_to_16d                   c 	 samples 1, channels 8
155038759    	test_16_to_16d                   c 	 samples 1, channels 11
17182130     	test_16_to_16d                   c 	 samples 12, channels 11
15140045     	test_16_to_16d                   c 	 samples 16, channels 8
13852334     	test_16_to_16d                   c 	 samples 22, channels 6
14600671     	test_16_to_16d                   c 	 samples 32, channels 4
5028410      	test_16_to_16d                   c 	 samples 47, channels 11
12663036     	test_16_to_16d                   c 	 samples 64, channels 2
4678800      	test_16_to_16d                   c 	 samples 65, channels 8
4417936      	test_16_to_16d                   c 	 samples 86, channels 6
10062386     	test_16_to_16d                   c 	 samples 128, channels 1
4099704      	test_16_to_16d                   c 	 samples 129, channels 4
3545596      	test_16_to_16d                   c 	 samples 257, channels 2
623845       	test_16_to_16d                   c 	 samples 373, channels 11
613312       	test_16_to_16d                   c 	 samples 512, channels 8
2703506      	test_16_to_16d                   c 	 samples 513, channels 1
543186       	test_16_to_16d                   c 	 samples 683, channels 6
532104       	test_16_to_16d                   c 	 samples 1024, channels 4
460267       	test_16_to_16d                   c 	 samples 2048, channels 2
307089       	test_16_to_16d                   c 	 samples 4096, channels 1
483091787    	test_16d_to_16                   c 	 samples 0, channels 1
515463917    	test_16d_to_16                   c 	 samples 0, channels 2
526315789    	test_16d_to_16                   c 	 samples 0, channels 4
558659217    	test_16d_to_16                   c 	 samples 0, channels 6
606060606    	test_16d_to_16                   c 	 samples 0, channels 8
460829493    	test_16d_to_16                   c 	 samples 0, channels 11
304878048    	test_16d_to_16                   c 	 samples 1, channels 1
338983050    	test_16d_to_16                   c 	 samples 1, channels 2
270270270    	test_16d_to_16                   c 	 samples 1, channels 4
167785234    	test_16d_to_16                   c 	 samples 1, channels 6
190476190    	test_16d_to_16                   c 	 samples 1, channels 8
162337662    	test_16d_to_16                   c 	 samples 1, channels 11
16015374     	test_16d_to_16                   c 	 samples 12, channels 11
15105740     	test_16d_to_16                   c 	 samples 16, channels 8
13835085     	test_16d_to_16                   c 	 samples 22, channels 6
14314342     	test_16d_to_16                   c 	 samples 32, channels 4
4923682      	test_16d_to_16                   c 	 samples 47, channels 11
12675877     	test_16d_to_16                   c 	 samples 64, channels 2
4655710      	test_16d_to_16                   c 	 samples 65, channels 8
4384811      	test_16d_to_16                   c 	 samples 86, channels 6
10020040     	test_16d_to_16                   c 	 samples 128, channels 1
4100209      	test_16d_to_16                   c 	 samples 129, channels 4
3518772      	test_16d_to_16                   c 	 samples 257, channels 2
643144       	test_16d_to_16                   c 	 samples 373, channels 11
627419       	test_16d_to_16                   c 	 samples 512, channels 8
2682403      	test_16d_to_16                   c 	 samples 513, channels 1
591404       	test_16d_to_16                   c 	 samples 683, channels 6
532643       	test_16d_to_16                   c 	 samples 1024, channels 4
457789       	test_16d_to_16                   c 	 samples 2048, channels 2
305306       	test_16d_to_16                   c 	 samples 4096, channels 1
335570469    	test_24_to_24d                   c 	 samples 0, channels 1
529100529    	test_24_to_24d                   c 	 samples 0, channels 2
529100529    	test_24_to_24d                   c 	 samples 0, channels 4
588235294    	test_24_to_24d                   c 	 samples 0, channels 6
561797752    	test_24_to_24d                   c 	 samples 0, channels 8
549450549    	test_24_to_24d                   c 	 samples 0, channels 11
320512820    	test_24_to_24d                   c 	 samples 1, channels 1
233100233    	test_24_to_24d                   c 	 samples 1, channels 2
179211469    	test_24_to_24d                   c 	 samples 1, channels 4
150150150    	test_24_to_24d                   c 	 samples 1, channels 6
128205128    	test_24_to_24d                   c 	 samples 1, channels 8
103199174    	test_24_to_24d                   c 	 samples 1, channels 11
11599582     	test_24_to_24d                   c 	 samples 12, channels 11
11161960     	test_24_to_24d                   c 	 samples 16, channels 8
11048502     	test_24_to_24d                   c 	 samples 22, channels 6
11150758     	test_24_to_24d                   c 	 samples 32, channels 4
2867630      	test_24_to_24d                   c 	 samples 47, channels 11
9411764      	test_24_to_24d                   c 	 samples 64, channels 2
2770159      	test_24_to_24d                   c 	 samples 65, channels 8
3084230      	test_24_to_24d                   c 	 samples 86, channels 6
6934812      	test_24_to_24d                   c 	 samples 128, channels 1
3074274      	test_24_to_24d                   c 	 samples 129, channels 4
2500312      	test_24_to_24d                   c 	 samples 257, channels 2
279507       	test_24_to_24d                   c 	 samples 373, channels 11
348940       	test_24_to_24d                   c 	 samples 512, channels 8
1157300      	test_24_to_24d                   c 	 samples 513, channels 1
395449       	test_24_to_24d                   c 	 samples 683, channels 6
395453       	test_24_to_24d                   c 	 samples 1024, channels 4
286120       	test_24_to_24d                   c 	 samples 2048, channels 2
229787       	test_24_to_24d                   c 	 samples 4096, channels 1
512820512    	test_24d_to_24                   c 	 samples 0, channels 1
571428571    	test_24d_to_24                   c 	 samples 0, channels 2
515463917    	test_24d_to_24                   c 	 samples 0, channels 4
564971751    	test_24d_to_24                   c 	 samples 0, channels 6
540540540    	test_24d_to_24                   c 	 samples 0, channels 8
558659217    	test_24d_to_24                   c 	 samples 0, channels 11
305810397    	test_24d_to_24                   c 	 samples 1, channels 1
253807106    	test_24d_to_24                   c 	 samples 1, channels 2
184501845    	test_24d_to_24                   c 	 samples 1, channels 4
155520995    	test_24d_to_24                   c 	 samples 1, channels 6
131406044    	test_24d_to_24                   c 	 samples 1, channels 8
107758620    	test_24d_to_24                   c 	 samples 1, channels 11
11080332     	test_24d_to_24                   c 	 samples 12, channels 11
6841817      	test_24d_to_24                   c 	 samples 16, channels 8
6937699      	test_24d_to_24                   c 	 samples 22, channels 6
7587253      	test_24d_to_24                   c 	 samples 32, channels 4
2869193      	test_24d_to_24                   c 	 samples 47, channels 11
1518303      	test_24d_to_24                   c 	 samples 64, channels 2
2770083      	test_24d_to_24                   c 	 samples 65, channels 8
3062505      	test_24d_to_24                   c 	 samples 86, channels 6
7018036      	test_24d_to_24                   c 	 samples 128, channels 1
3066920      	test_24d_to_24                   c 	 samples 129, channels 4
2498688      	test_24d_to_24                   c 	 samples 257, channels 2
294556       	test_24d_to_24                   c 	 samples 373, channels 11
357473       	test_24d_to_24                   c 	 samples 512, channels 8
1809136      	test_24d_to_24                   c 	 samples 513, channels 1
398254       	test_24d_to_24                   c 	 samples 683, channels 6
397053       	test_24d_to_24                   c 	 samples 1024, channels 4
281566       	test_24d_to_24                   c 	 samples 2048, channels 2
226383       	test_24d_to_24                   c 	 samples 4096, channels 1
487804878    	test_32_to_32d                   c 	 samples 0, channels 1
515463917    	test_32_to_32d                   c 	 samples 0, channels 2
584795321    	test_32_to_32d                   c 	 samples 0, channels 4
598802395    	test_32_to_32d                   c 	 samples 0, channels 6
606060606    	test_32_to_32d                   c 	 samples 0, channels 8
602409638    	test_32_to_32d                   c 	 samples 0, channels 11
371747211    	test_32_to_32d                   c 	 samples 1, channels 1
336700336    	test_32_to_32d                   c 	 samples 1, channels 2
208333333    	test_32_to_32d                   c 	 samples 1, channels 4
167785234    	test_32_to_32d                   c 	 samples 1, channels 6
184501845    	test_32_to_32d                   c 	 samples 1, channels 8
159489633    	test_32_to_32d                   c 	 samples 1, channels 11
17137960     	test_32_to_32d                   c 	 samples 12, channels 11
16972165     	test_32_to_32d                   c 	 samples 16, channels 8
15696123     	test_32_to_32d                   c 	 samples 22, channels 6
13232764     	test_32_to_32d                   c 	 samples 32, channels 4
5030940      	test_32_to_32d                   c 	 samples 47, channels 11
12445550     	test_32_to_32d                   c 	 samples 64, channels 2
4838865      	test_32_to_32d                   c 	 samples 65, channels 8
4597489      	test_32_to_32d                   c 	 samples 86, channels 6
10105092     	test_32_to_32d                   c 	 samples 128, channels 1
3972825      	test_32_to_32d                   c 	 samples 129, channels 4
3515803      	test_32_to_32d                   c 	 samples 257, channels 2
358012       	test_32_to_32d                   c 	 samples 373, channels 11
535991       	test_32_to_32d                   c 	 samples 512, channels 8
2706286      	test_32_to_32d                   c 	 samples 513, channels 1
572957       	test_32_to_32d                   c 	 samples 683, channels 6
332419       	test_32_to_32d                   c 	 samples 1024, channels 4
453467       	test_32_to_32d                   c 	 samples 2048, channels 2
342732       	test_32_to_32d                   c 	 samples 4096, channels 1
398406374    	test_32d_to_32                   c 	 samples 0, channels 1
520833333    	test_32d_to_32                   c 	 samples 0, channels 2
584795321    	test_32d_to_32                   c 	 samples 0, channels 4
602409638    	test_32d_to_32                   c 	 samples 0, channels 6
606060606    	test_32d_to_32                   c 	 samples 0, channels 8
564971751    	test_32d_to_32                   c 	 samples 0, channels 11
429184549    	test_32d_to_32                   c 	 samples 1, channels 1
375939849    	test_32d_to_32                   c 	 samples 1, channels 2
209643605    	test_32d_to_32                   c 	 samples 1, channels 4
168350168    	test_32d_to_32                   c 	 samples 1, channels 6
204081632    	test_32d_to_32                   c 	 samples 1, channels 8
167785234    	test_32d_to_32                   c 	 samples 1, channels 11
17006802     	test_32d_to_32                   c 	 samples 12, channels 11
16966406     	test_32d_to_32                   c 	 samples 16, channels 8
15790304     	test_32d_to_32                   c 	 samples 22, channels 6
13236267     	test_32d_to_32                   c 	 samples 32, channels 4
4891171      	test_32d_to_32                   c 	 samples 47, channels 11
12321340     	test_32d_to_32                   c 	 samples 64, channels 2
4827419      	test_32d_to_32                   c 	 samples 65, channels 8
4579803      	test_32d_to_32                   c 	 samples 86, channels 6
9886307      	test_32d_to_32                   c 	 samples 128, channels 1
3978516      	test_32d_to_32                   c 	 samples 129, channels 4
3536693      	test_32d_to_32                   c 	 samples 257, channels 2
601880       	test_32d_to_32                   c 	 samples 373, channels 11
626613       	test_32d_to_32                   c 	 samples 512, channels 8
2708999      	test_32d_to_32                   c 	 samples 513, channels 1
563148       	test_32d_to_32                   c 	 samples 683, channels 6
270446       	test_32d_to_32                   c 	 samples 1024, channels 4
457462       	test_32d_to_32                   c 	 samples 2048, channels 2
343388       	test_32d_to_32                   c 	 samples 4096, channels 1
361010830    	test_8_to_8d                     c 	 samples 0, channels 1
571428571    	test_8_to_8d                     c 	 samples 0, channels 2
552486187    	test_8_to_8d                     c 	 samples 0, channels 4
602409638    	test_8_to_8d                     c 	 samples 0, channels 6
602409638    	test_8_to_8d                     c 	 samples 0, channels 8
602409638    	test_8_to_8d                     c 	 samples 0, channels 11
421940928    	test_8_to_8d                     c 	 samples 1, channels 1
336700336    	test_8_to_8d                     c 	 samples 1, channels 2
220264317    	test_8_to_8d                     c 	 samples 1, channels 4
155520995    	test_8_to_8d                     c 	 samples 1, channels 6
180831826    	test_8_to_8d                     c 	 samples 1, channels 8
158478605    	test_8_to_8d                     c 	 samples 1, channels 11
17370158     	test_8_to_8d                     c 	 samples 12, channels 11
16886187     	test_8_to_8d                     c 	 samples 16, channels 8
15971889     	test_8_to_8d                     c 	 samples 22, channels 6
13331555     	test_8_to_8d                     c 	 samples 32, channels 4
5021088      	test_8_to_8d                     c 	 samples 47, channels 11
12773023     	test_8_to_8d                     c 	 samples 64, channels 2
2463114      	test_8_to_8d                     c 	 samples 65, channels 8
4604687      	test_8_to_8d                     c 	 samples 86, channels 6
9095870      	test_8_to_8d                     c 	 samples 128, channels 1
554443       	test_8_to_8d                     c 	 samples 129, channels 4
3570280      	test_8_to_8d                     c 	 samples 257, channels 2
648365       	test_8_to_8d                     c 	 samples 373, channels 11
634549       	test_8_to_8d                     c 	 samples 512, channels 8
2380385      	test_8_to_8d                     c 	 samples 513, channels 1
448645       	test_8_to_8d                     c 	 samples 683, channels 6
532770       	test_8_to_8d                     c 	 samples 1024, channels 4
457594       	test_8_to_8d                     c 	 samples 2048, channels 2
322561       	test_8_to_8d                     c 	 samples 4096, channels 1
328947368    	test_8d_to_8                     c 	 samples 0, channels 1
520833333    	test_8d_to_8                     c 	 samples 0, channels 2
561797752    	test_8d_to_8                     c 	 samples 0, channels 4
555555555    	test_8d_to_8                     c 	 samples 0, channels 6
564971751    	test_8d_to_8                     c 	 samples 0, channels 8
568181818    	test_8d_to_8                     c 	 samples 0, channels 11
398406374    	test_8d_to_8                     c 	 samples 1, channels 1
316455696    	test_8d_to_8                     c 	 samples 1, channels 2
295857988    	test_8d_to_8                     c 	 samples 1, channels 4
190476190    	test_8d_to_8                     c 	 samples 1, channels 6
212314225    	test_8d_to_8                     c 	 samples 1, channels 8
165016501    	test_8d_to_8                     c 	 samples 1, channels 11
17117425     	test_8d_to_8                     c 	 samples 12, channels 11
16823687     	test_8d_to_8                     c 	 samples 16, channels 8
15693659     	test_8d_to_8                     c 	 samples 22, channels 6
13390465     	test_8d_to_8                     c 	 samples 32, channels 4
5027904      	test_8d_to_8                     c 	 samples 47, channels 11
12521913     	test_8d_to_8                     c 	 samples 64, channels 2
4844022      	test_8d_to_8                     c 	 samples 65, channels 8
4615526      	test_8d_to_8                     c 	 samples 86, channels 6
9057150      	test_8d_to_8                     c 	 samples 128, channels 1
3982635      	test_8d_to_8                     c 	 samples 129, channels 4
3563791      	test_8d_to_8                     c 	 samples 257, channels 2
645248       	test_8d_to_8                     c 	 samples 373, channels 11
635525       	test_8d_to_8                     c 	 samples 512, channels 8
2384074      	test_8d_to_8                     c 	 samples 513, channels 1
598021       	test_8d_to_8                     c 	 samples 683, channels 6
342476       	test_8d_to_8                     c 	 samples 1024, channels 4
423870       	test_8d_to_8                     c 	 samples 2048, channels 2
269950       	test_8d_to_8                     c 	 samples 4096, channels 1
166944908    	test_f32_s16                     c 	 samples 0, channels 1
526315789    	test_f32_s16                     c 	 samples 0, channels 2
549450549    	test_f32_s16                     c 	 samples 0, channels 4
602409638    	test_f32_s16                     c 	 samples 0, channels 6
602409638    	test_f32_s16                     c 	 samples 0, channels 8
606060606    	test_f32_s16                     c 	 samples 0, channels 11
321543408    	test_f32_s16                     c 	 samples 1, channels 1
254452926    	test_f32_s16                     c 	 samples 1, channels 2
169779286    	test_f32_s16                     c 	 samples 1, channels 4
130548302    	test_f32_s16                     c 	 samples 1, channels 6
106496272    	test_f32_s16                     c 	 samples 1, channels 8
84674005     	test_f32_s16                     c 	 samples 1, channels 11
9207255      	test_f32_s16                     c 	 samples 12, channels 11
9475978      	test_f32_s16                     c 	 samples 16, channels 8
9231053      	test_f32_s16                     c 	 samples 22, channels 6
9470593      	test_f32_s16                     c 	 samples 32, channels 4
2467917      	test_f32_s16                     c 	 samples 47, channels 11
9499382      	test_f32_s16                     c 	 samples 64, channels 2
2457002      	test_f32_s16                     c 	 samples 65, channels 8
2473472      	test_f32_s16                     c 	 samples 86, channels 6
9438414      	test_f32_s16                     c 	 samples 128, channels 1
2475308      	test_f32_s16                     c 	 samples 129, channels 4
2481081      	test_f32_s16                     c 	 samples 257, channels 2
186833       	test_f32_s16                     c 	 samples 373, channels 11
291408       	test_f32_s16                     c 	 samples 512, channels 8
2489543      	test_f32_s16                     c 	 samples 513, channels 1
314550       	test_f32_s16                     c 	 samples 683, channels 6
269347       	test_f32_s16                     c 	 samples 1024, channels 4
289805       	test_f32_s16                     c 	 samples 2048, channels 2
260899       	test_f32_s16                     c 	 samples 4096, channels 1
338983050    	test_f32_s16d                    c 	 samples 0, channels 1
515463917    	test_f32_s16d                    c 	 samples 0, channels 2
549450549    	test_f32_s16d                    c 	 samples 0, channels 4
561797752    	test_f32_s16d                    c 	 samples 0, channels 6
546448087    	test_f32_s16d                    c 	 samples 0, channels 8
598802395    	test_f32_s16d                    c 	 samples 0, channels 11
254452926    	test_f32_s16d                    c 	 samples 1, channels 1
198019801    	test_f32_s16d                    c 	 samples 1, channels 2
151057401    	test_f32_s16d                    c 	 samples 1, channels 4
115207373    	test_f32_s16d                    c 	 samples 1, channels 6
96153846     	test_f32_s16d                    c 	 samples 1, channels 8
79113924     	test_f32_s16d                    c 	 samples 1, channels 11
8497620      	test_f32_s16d                    c 	 samples 12, channels 11
8594018      	test_f32_s16d                    c 	 samples 16, channels 8
7956082      	test_f32_s16d                    c 	 samples 22, channels 6
7427764      	test_f32_s16d                    c 	 samples 32, channels 4
2218573      	test_f32_s16d                    c 	 samples 47, channels 11
6588483      	test_f32_s16d                    c 	 samples 64, channels 2
2137802      	test_f32_s16d                    c 	 samples 65, channels 8
2066329      	test_f32_s16d                    c 	 samples 86, channels 6
5309264      	test_f32_s16d                    c 	 samples 128, channels 1
1945411      	test_f32_s16d                    c 	 samples 129, channels 4
1507567      	test_f32_s16d                    c 	 samples 257, channels 2
282237       	test_f32_s16d                    c 	 samples 373, channels 11
248410       	test_f32_s16d                    c 	 samples 512, channels 8
1399168      	test_f32_s16d                    c 	 samples 513, channels 1
254776       	test_f32_s16d                    c 	 samples 683, channels 6
228355       	test_f32_s16d                    c 	 samples 1024, channels 4
217473       	test_f32_s16d                    c 	 samples 2048, channels 2
167067       	test_f32_s16d                    c 	 samples 4096, channels 1
448430493    	test_f32_s24                     c 	 samples 0, channels 1
561797752    	test_f32_s24                     c 	 samples 0, channels 2
581395348    	test_f32_s24                     c 	 samples 0, channels 4
598802395    	test_f32_s24                     c 	 samples 0, channels 6
606060606    	test_f32_s24                     c 	 samples 0, channels 8
602409638    	test_f32_s24                     c 	 samples 0, channels 11
223713646    	test_f32_s24                     c 	 samples 1, channels 1
184842883    	test_f32_s24                     c 	 samples 1, channels 2
138121546    	test_f32_s24                     c 	 samples 1, channels 4
99403578     	test_f32_s24                     c 	 samples 1, channels 6
81433224     	test_f32_s24                     c 	 samples 1, channels 8
70028011     	test_f32_s24                     c 	 samples 1, channels 11
7828401      	test_f32_s24                     c 	 samples 12, channels 11
8075587      	test_f32_s24                     c 	 samples 16, channels 8
7777864      	test_f32_s24                     c 	 samples 22, channels 6
8055421      	test_f32_s24                     c 	 samples 32, channels 4
910108       	test_f32_s24                     c 	 samples 47, channels 11
8070373      	test_f32_s24                     c 	 samples 64, channels 2
2092312      	test_f32_s24                     c 	 samples 65, channels 8
2095733      	test_f32_s24                     c 	 samples 86, channels 6
8036001      	test_f32_s24                     c 	 samples 128, channels 1
2108236      	test_f32_s24                     c 	 samples 129, channels 4
2114880      	test_f32_s24                     c 	 samples 257, channels 2
128509       	test_f32_s24                     c 	 samples 373, channels 11
148935       	test_f32_s24                     c 	 samples 512, channels 8
2112914      	test_f32_s24                     c 	 samples 513, channels 1
265784       	test_f32_s24                     c 	 samples 683, channels 6
217637       	test_f32_s24                     c 	 samples 1024, channels 4
189121       	test_f32_s24                     c 	 samples 2048, channels 2
249368       	test_f32_s24                     c 	 samples 4096, channels 1
18608113     	test_f32_s24_32                  c 	 samples 0, channels 1
523560209    	test_f32_s24_32                  c 	 samples 0, channels 2
584795321    	test_f32_s24_32                  c 	 samples 0, channels 4
606060606    	test_f32_s24_32                  c 	 samples 0, channels 6
602409638    	test_f32_s24_32                  c 	 samples 0, channels 8
606060606    	test_f32_s24_32                  c 	 samples 0, channels 11
323624595    	test_f32_s24_32                  c 	 samples 1, channels 1
261780104    	test_f32_s24_32                  c 	 samples 1, channels 2
168918918    	test_f32_s24_32                  c 	 samples 1, channels 4
132450331    	test_f32_s24_32                  c 	 samples 1, channels 6
114547537    	test_f32_s24_32                  c 	 samples 1, channels 8
88573959     	test_f32_s24_32                  c 	 samples 1, channels 11
9190331      	test_f32_s24_32                  c 	 samples 12, channels 11
9479571      	test_f32_s24_32                  c 	 samples 16, channels 8
9201324      	test_f32_s24_32                  c 	 samples 22, channels 6
9474182      	test_f32_s24_32                  c 	 samples 32, channels 4
2469379      	test_f32_s24_32                  c 	 samples 47, channels 11
9446438      	test_f32_s24_32                  c 	 samples 64, channels 2
2452723      	test_f32_s24_32                  c 	 samples 65, channels 8
2467003      	test_f32_s24_32                  c 	 samples 86, channels 6
9439305      	test_f32_s24_32                  c 	 samples 128, channels 1
1750210      	test_f32_s24_32                  c 	 samples 129, channels 4
2480404      	test_f32_s24_32                  c 	 samples 257, channels 2
284831       	test_f32_s24_32                  c 	 samples 373, channels 11
285526       	test_f32_s24_32                  c 	 samples 512, channels 8
2489357      	test_f32_s24_32                  c 	 samples 513, channels 1
316056       	test_f32_s24_32                  c 	 samples 683, channels 6
284705       	test_f32_s24_32                  c 	 samples 1024, channels 4
269217       	test_f32_s24_32                  c 	 samples 2048, channels 2
316344       	test_f32_s24_32                  c 	 samples 4096, channels 1
469483568    	test_f32_s24_32d                 c 	 samples 0, channels 1
534759358    	test_f32_s24_32d                 c 	 samples 0, channels 2
574712643    	test_f32_s24_32d                 c 	 samples 0, channels 4
602409638    	test_f32_s24_32d                 c 	 samples 0, channels 6
602409638    	test_f32_s24_32d                 c 	 samples 0, channels 8
602409638    	test_f32_s24_32d                 c 	 samples 0, channels 11
251256281    	test_f32_s24_32d                 c 	 samples 1, channels 1
200000000    	test_f32_s24_32d                 c 	 samples 1, channels 2
149031296    	test_f32_s24_32d                 c 	 samples 1, channels 4
116959064    	test_f32_s24_32d                 c 	 samples 1, channels 6
97751710     	test_f32_s24_32d                 c 	 samples 1, channels 8
78492935     	test_f32_s24_32d                 c 	 samples 1, channels 11
8477449      	test_f32_s24_32d                 c 	 samples 12, channels 11
8555051      	test_f32_s24_32d                 c 	 samples 16, channels 8
7975753      	test_f32_s24_32d                 c 	 samples 22, channels 6
7416196      	test_f32_s24_32d                 c 	 samples 32, channels 4
2218623      	test_f32_s24_32d                 c 	 samples 47, channels 11
6622078      	test_f32_s24_32d                 c 	 samples 64, channels 2
2125850      	test_f32_s24_32d                 c 	 samples 65, channels 8
2067354      	test_f32_s24_32d                 c 	 samples 86, channels 6
5294927      	test_f32_s24_32d                 c 	 samples 128, channels 1
1937909      	test_f32_s24_32d                 c 	 samples 129, channels 4
1730073      	test_f32_s24_32d                 c 	 samples 257, channels 2
211415       	test_f32_s24_32d                 c 	 samples 373, channels 11
223738       	test_f32_s24_32d                 c 	 samples 512, channels 8
1167487      	test_f32_s24_32d                 c 	 samples 513, channels 1
208654       	test_f32_s24_32d                 c 	 samples 683, channels 6
177003       	test_f32_s24_32d                 c 	 samples 1024, channels 4
187467       	test_f32_s24_32d                 c 	 samples 2048, channels 2
165240       	test_f32_s24_32d                 c 	 samples 4096, channels 1
471698113    	test_f32_s24d                    c 	 samples 0, channels 1
526315789    	test_f32_s24d                    c 	 samples 0, channels 2
598802395    	test_f32_s24d                    c 	 samples 0, channels 4
595238095    	test_f32_s24d                    c 	 samples 0, channels 6
558659217    	test_f32_s24d                    c 	 samples 0, channels 8
598802395    	test_f32_s24d                    c 	 samples 0, channels 11
228832951    	test_f32_s24d                    c 	 samples 1, channels 1
179211469    	test_f32_s24d                    c 	 samples 1, channels 2
127064803    	test_f32_s24d                    c 	 samples 1, channels 4
102145045    	test_f32_s24d                    c 	 samples 1, channels 6
84104289     	test_f32_s24d                    c 	 samples 1, channels 8
72621641     	test_f32_s24d                    c 	 samples 1, channels 11
7349158      	test_f32_s24d                    c 	 samples 12, channels 11
7350238      	test_f32_s24d                    c 	 samples 16, channels 8
6961364      	test_f32_s24d                    c 	 samples 22, channels 6
6779661      	test_f32_s24d                    c 	 samples 32, channels 4
1890788      	test_f32_s24d                    c 	 samples 47, channels 11
5853087      	test_f32_s24d                    c 	 samples 64, channels 2
1841518      	test_f32_s24d                    c 	 samples 65, channels 8
1778947      	test_f32_s24d                    c 	 samples 86, channels 6
4804689      	test_f32_s24d                    c 	 samples 128, channels 1
1710629      	test_f32_s24d                    c 	 samples 129, channels 4
1579853      	test_f32_s24d                    c 	 samples 257, channels 2
237479       	test_f32_s24d                    c 	 samples 373, channels 11
191003       	test_f32_s24d                    c 	 samples 512, channels 8
1153695      	test_f32_s24d                    c 	 samples 513, channels 1
191251       	test_f32_s24d                    c 	 samples 683, channels 6
201192       	test_f32_s24d                    c 	 samples 1024, channels 4
182251       	test_f32_s24d                    c 	 samples 2048, channels 2
98201        	test_f32_s24d                    c 	 samples 4096, channels 1
343642611    	test_f32_s32                     c 	 samples 0, channels 1
500000000    	test_f32_s32                     c 	 samples 0, channels 2
526315789    	test_f32_s32                     c 	 samples 0, channels 4
546448087    	test_f32_s32                     c 	 samples 0, channels 6
546448087    	test_f32_s32                     c 	 samples 0, channels 8
546448087    	test_f32_s32                     c 	 samples 0, channels 11
315457413    	test_f32_s32                     c 	 samples 1, channels 1
267379679    	test_f32_s32                     c 	 samples 1, channels 2
170068027    	test_f32_s32                     c 	 samples 1, channels 4
131752305    	test_f32_s32                     c 	 samples 1, channels 6
112107623    	test_f32_s32                     c 	 samples 1, channels 8
88495575     	test_f32_s32                     c 	 samples 1, channels 11
9198785      	test_f32_s32                     c 	 samples 12, channels 11
9479571      	test_f32_s32                     c 	 samples 16, channels 8
9221689      	test_f32_s32                     c 	 samples 22, channels 6
9471490      	test_f32_s32                     c 	 samples 32, channels 4
2469135      	test_f32_s32                     c 	 samples 47, channels 11
9455370      	test_f32_s32                     c 	 samples 64, channels 2
2451761      	test_f32_s32                     c 	 samples 65, channels 8
1123368      	test_f32_s32                     c 	 samples 86, channels 6
1072972      	test_f32_s32                     c 	 samples 128, channels 1
1555403      	test_f32_s32                     c 	 samples 129, channels 4
2268190      	test_f32_s32                     c 	 samples 257, channels 2
315747       	test_f32_s32                     c 	 samples 373, channels 11
315664       	test_f32_s32                     c 	 samples 512, channels 8
2483484      	test_f32_s32                     c 	 samples 513, channels 1
255493       	test_f32_s32                     c 	 samples 683, channels 6
198450       	test_f32_s32                     c 	 samples 1024, channels 4
187972       	test_f32_s32                     c 	 samples 2048, channels 2
209824       	test_f32_s32                     c 	 samples 4096, channels 1
338983050    	test_f32_s32d                    c 	 samples 0, channels 1
507614213    	test_f32_s32d                    c 	 samples 0, channels 2
564971751    	test_f32_s32d                    c 	 samples 0, channels 4
578034682    	test_f32_s32d                    c 	 samples 0, channels 6
602409638    	test_f32_s32d                    c 	 samples 0, channels 8
602409638    	test_f32_s32d                    c 	 samples 0, channels 11
257731958    	test_f32_s32d                    c 	 samples 1, channels 1
210970464    	test_f32_s32d                    c 	 samples 1, channels 2
152671755    	test_f32_s32d                    c 	 samples 1, channels 4
115207373    	test_f32_s32d                    c 	 samples 1, channels 6
95328884     	test_f32_s32d                    c 	 samples 1, channels 8
79239302     	test_f32_s32d                    c 	 samples 1, channels 11
8502678      	test_f32_s32d                    c 	 samples 12, channels 11
8530967      	test_f32_s32d                    c 	 samples 16, channels 8
7970667      	test_f32_s32d                    c 	 samples 22, channels 6
7437156      	test_f32_s32d                    c 	 samples 32, channels 4
2216606      	test_f32_s32d                    c 	 samples 47, channels 11
6605892      	test_f32_s32d                    c 	 samples 64, channels 2
2103447      	test_f32_s32d                    c 	 samples 65, channels 8
2046454      	test_f32_s32d                    c 	 samples 86, channels 6
5307855      	test_f32_s32d                    c 	 samples 128, channels 1
1315668      	test_f32_s32d                    c 	 samples 129, channels 4
1724346      	test_f32_s32d                    c 	 samples 257, channels 2
239698       	test_f32_s32d                    c 	 samples 373, channels 11
266168       	test_f32_s32d                    c 	 samples 512, channels 8
693216       	test_f32_s32d                    c 	 samples 513, channels 1
243304       	test_f32_s32d                    c 	 samples 683, channels 6
249860       	test_f32_s32d                    c 	 samples 1024, channels 4
219991       	test_f32_s32d                    c 	 samples 2048, channels 2
146206       	test_f32_s32d                    c 	 samples 4096, channels 1
237529691    	test_f32_u8                      c 	 samples 0, channels 1
602409638    	test_f32_u8                      c 	 samples 0, channels 2
602409638    	test_f32_u8                      c 	 samples 0, channels 4
606060606    	test_f32_u8                      c 	 samples 0, channels 6
537634408    	test_f32_u8                      c 	 samples 0, channels 8
602409638    	test_f32_u8                      c 	 samples 0, channels 11
78802206     	test_f32_u8                      c 	 samples 1, channels 1
233100233    	test_f32_u8                      c 	 samples 1, channels 2
144508670    	test_f32_u8                      c 	 samples 1, channels 4
116822429    	test_f32_u8                      c 	 samples 1, channels 6
97847358     	test_f32_u8                      c 	 samples 1, channels 8
74738415     	test_f32_u8                      c 	 samples 1, channels 11
7744133      	test_f32_u8                      c 	 samples 12, channels 11
8000000      	test_f32_u8                      c 	 samples 16, channels 8
7748934      	test_f32_u8                      c 	 samples 22, channels 6
7992966      	test_f32_u8                      c 	 samples 32, channels 4
2033594      	test_f32_u8                      c 	 samples 47, channels 11
7987858      	test_f32_u8                      c 	 samples 64, channels 2
2029591      	test_f32_u8                      c 	 samples 65, channels 8
2043401      	test_f32_u8                      c 	 samples 86, channels 6
7912018      	test_f32_u8                      c 	 samples 128, channels 1
2044989      	test_f32_u8                      c 	 samples 129, channels 4
2043944      	test_f32_u8                      c 	 samples 257, channels 2
258438       	test_f32_u8                      c 	 samples 373, channels 11
236505       	test_f32_u8                      c 	 samples 512, channels 8
2056724      	test_f32_u8                      c 	 samples 513, channels 1
239802       	test_f32_u8                      c 	 samples 683, channels 6
234924       	test_f32_u8                      c 	 samples 1024, channels 4
258567       	test_f32_u8                      c 	 samples 2048, channels 2
224798       	test_f32_u8                      c 	 samples 4096, channels 1
502512562    	test_f32_u8d                     c 	 samples 0, channels 1
523560209    	test_f32_u8d                     c 	 samples 0, channels 2
546448087    	test_f32_u8d                     c 	 samples 0, channels 4
598802395    	test_f32_u8d                     c 	 samples 0, channels 6
602409638    	test_f32_u8d                     c 	 samples 0, channels 8
602409638    	test_f32_u8d                     c 	 samples 0, channels 11
253164556    	test_f32_u8d                     c 	 samples 1, channels 1
198807157    	test_f32_u8d                     c 	 samples 1, channels 2
137362637    	test_f32_u8d                     c 	 samples 1, channels 4
112107623    	test_f32_u8d                     c 	 samples 1, channels 6
91827364     	test_f32_u8d                     c 	 samples 1, channels 8
72886297     	test_f32_u8d                     c 	 samples 1, channels 11
7641754      	test_f32_u8d                     c 	 samples 12, channels 11
7781495      	test_f32_u8d                     c 	 samples 16, channels 8
7375719      	test_f32_u8d                     c 	 samples 22, channels 6
7036307      	test_f32_u8d                     c 	 samples 32, channels 4
1972736      	test_f32_u8d                     c 	 samples 47, channels 11
6028817      	test_f32_u8d                     c 	 samples 64, channels 2
783422       	test_f32_u8d                     c 	 samples 65, channels 8
1611395      	test_f32_u8d                     c 	 samples 86, channels 6
4896200      	test_f32_u8d                     c 	 samples 128, channels 1
1854874      	test_f32_u8d                     c 	 samples 129, channels 4
1570327      	test_f32_u8d                     c 	 samples 257, channels 2
196230       	test_f32_u8d                     c 	 samples 373, channels 11
246071       	test_f32_u8d                     c 	 samples 512, channels 8
1264670      	test_f32_u8d                     c 	 samples 513, channels 1
189376       	test_f32_u8d                     c 	 samples 683, channels 6
235206       	test_f32_u8d                     c 	 samples 1024, channels 4
175801       	test_f32_u8d                     c 	 samples 2048, channels 2
150194       	test_f32_u8d                     c 	 samples 4096, channels 1
469483568    	test_f32d_s16                    c 	 samples 0, channels 1
119760479    	test_f32d_s16                    avx2 	 samples 0, channels 1
99108027     	test_f32d_s16                    sse2 	 samples 0, channels 1
518134715    	test_f32d_s16                    c 	 samples 0, channels 2
159235668    	test_f32d_s16                    sse2 	 samples 0, channels 2
142857142    	test_f32d_s16                    avx2 	 samples 0, channels 2
598802395    	test_f32d_s16                    c 	 samples 0, channels 4
145348837    	test_f32d_s16                    sse2 	 samples 0, channels 4
121212121    	test_f32d_s16                    avx2 	 samples 0, channels 4
591715976    	test_f32d_s16                    c 	 samples 0, channels 6
116144018    	test_f32d_s16                    sse2 	 samples 0, channels 6
93545369     	test_f32d_s16                    avx2 	 samples 0, channels 6
602409638    	test_f32d_s16                    c 	 samples 0, channels 8
129032258    	test_f32d_s16                    sse2 	 samples 0, channels 8
99502487     	test_f32d_s16                    avx2 	 samples 0, channels 8
606060606    	test_f32d_s16                    c 	 samples 0, channels 11
91157702     	test_f32d_s16                    sse2 	 samples 0, channels 11
74460163     	test_f32d_s16                    avx2 	 samples 0, channels 11
294985250    	test_f32d_s16                    c 	 samples 1, channels 1
169779286    	test_f32d_s16                    sse2 	 samples 1, channels 1
166389351    	test_f32d_s16                    avx2 	 samples 1, channels 1
221729490    	test_f32d_s16                    c 	 samples 1, channels 2
128369704    	test_f32d_s16                    sse2 	 samples 1, channels 2
111607142    	test_f32d_s16                    avx2 	 samples 1, channels 2
148367952    	test_f32d_s16                    c 	 samples 1, channels 4
100401606    	test_f32d_s16                    sse2 	 samples 1, channels 4
88495575     	test_f32d_s16                    avx2 	 samples 1, channels 4
115606936    	test_f32d_s16                    c 	 samples 1, channels 6
78125000     	test_f32d_s16                    sse2 	 samples 1, channels 6
66269052     	test_f32d_s16                    avx2 	 samples 1, channels 6
97465886     	test_f32d_s16                    c 	 samples 1, channels 8
74906367     	test_f32d_s16                    sse2 	 samples 1, channels 8
59523809     	test_f32d_s16                    avx2 	 samples 1, channels 8
75757575     	test_f32d_s16                    c 	 samples 1, channels 11
46189376     	test_f32d_s16                    sse2 	 samples 1, channels 11
41237113     	test_f32d_s16                    avx2 	 samples 1, channels 11
26511134     	test_f32d_s16                    sse2 	 samples 12, channels 11
8781944      	test_f32d_s16                    avx2 	 samples 12, channels 11
8280202      	test_f32d_s16                    c 	 samples 12, channels 11
39354584     	test_f32d_s16                    sse2 	 samples 16, channels 8
35984166     	test_f32d_s16                    avx2 	 samples 16, channels 8
8298755      	test_f32d_s16                    c 	 samples 16, channels 8
8463817      	test_f32d_s16                    avx2 	 samples 22, channels 6
7797878      	test_f32d_s16                    c 	 samples 22, channels 6
2978583      	test_f32d_s16                    sse2 	 samples 22, channels 6
42301184     	test_f32d_s16                    avx2 	 samples 32, channels 4
24912805     	test_f32d_s16                    sse2 	 samples 32, channels 4
7119971      	test_f32d_s16                    c 	 samples 32, channels 4
2322286      	test_f32d_s16                    sse2 	 samples 47, channels 11
2306964      	test_f32d_s16                    avx2 	 samples 47, channels 11
1320306      	test_f32d_s16                    c 	 samples 47, channels 11
35398230     	test_f32d_s16                    avx2 	 samples 64, channels 2
16835016     	test_f32d_s16                    sse2 	 samples 64, channels 2
6442468      	test_f32d_s16                    c 	 samples 64, channels 2
2373999      	test_f32d_s16                    sse2 	 samples 65, channels 8
2333722      	test_f32d_s16                    avx2 	 samples 65, channels 8
1384715      	test_f32d_s16                    c 	 samples 65, channels 8
2391429      	test_f32d_s16                    sse2 	 samples 86, channels 6
2385325      	test_f32d_s16                    avx2 	 samples 86, channels 6
1976987      	test_f32d_s16                    c 	 samples 86, channels 6
25367833     	test_f32d_s16                    avx2 	 samples 128, channels 1
14390559     	test_f32d_s16                    sse2 	 samples 128, channels 1
5589090      	test_f32d_s16                    c 	 samples 128, channels 1
2392573      	test_f32d_s16                    sse2 	 samples 129, channels 4
2378913      	test_f32d_s16                    avx2 	 samples 129, channels 4
1844882      	test_f32d_s16                    c 	 samples 129, channels 4
2524806      	test_f32d_s16                    sse2 	 samples 257, channels 2
2494263      	test_f32d_s16                    avx2 	 samples 257, channels 2
1674284      	test_f32d_s16                    c 	 samples 257, channels 2
263666       	test_f32d_s16                    sse2 	 samples 373, channels 11
258002       	test_f32d_s16                    c 	 samples 373, channels 11
228606       	test_f32d_s16                    avx2 	 samples 373, channels 11
2680318      	test_f32d_s16                    avx2 	 samples 512, channels 8
2049306      	test_f32d_s16                    sse2 	 samples 512, channels 8
242480       	test_f32d_s16                    c 	 samples 512, channels 8
7420599      	test_f32d_s16                    sse2 	 samples 513, channels 1
1179982      	test_f32d_s16                    c 	 samples 513, channels 1
1137307      	test_f32d_s16                    avx2 	 samples 513, channels 1
309525       	test_f32d_s16                    avx2 	 samples 683, channels 6
296532       	test_f32d_s16                    sse2 	 samples 683, channels 6
256831       	test_f32d_s16                    c 	 samples 683, channels 6
2864426      	test_f32d_s16                    avx2 	 samples 1024, channels 4
2067226      	test_f32d_s16                    sse2 	 samples 1024, channels 4
216818       	test_f32d_s16                    c 	 samples 1024, channels 4
1756142      	test_f32d_s16                    avx2 	 samples 2048, channels 2
740247       	test_f32d_s16                    sse2 	 samples 2048, channels 2
199753       	test_f32d_s16                    c 	 samples 2048, channels 2
988425       	test_f32d_s16                    avx2 	 samples 4096, channels 1
857691       	test_f32d_s16                    sse2 	 samples 4096, channels 1
163210       	test_f32d_s16                    c 	 samples 4096, channels 1
318471337    	test_f32d_s16_2                  avx2 	 samples 0, channels 2
246913580    	test_f32d_s16_2                  sse2 	 samples 0, channels 2
234192037    	test_f32d_s16_2                  avx2 	 samples 1, channels 2
227790432    	test_f32d_s16_2                  sse2 	 samples 1, channels 2
108577633    	test_f32d_s16_2                  avx2 	 samples 64, channels 2
73367571     	test_f32d_s16_2                  sse2 	 samples 64, channels 2
2558788      	test_f32d_s16_2                  sse2 	 samples 257, channels 2
2555910      	test_f32d_s16_2                  avx2 	 samples 257, channels 2
4749465      	test_f32d_s16_2                  avx2 	 samples 2048, channels 2
2810488      	test_f32d_s16_2                  sse2 	 samples 2048, channels 2
265251989    	test_f32d_s16_4                  avx2 	 samples 0, channels 4
150150150    	test_f32d_s16_4                  avx2 	 samples 1, channels 4
67204301     	test_f32d_s16_4                  avx2 	 samples 32, channels 4
2535047      	test_f32d_s16_4                  avx2 	 samples 129, channels 4
3816648      	test_f32d_s16_4                  avx2 	 samples 1024, channels 4
492610837    	test_f32d_s16d                   c 	 samples 0, channels 1
520833333    	test_f32d_s16d                   c 	 samples 0, channels 2
561797752    	test_f32d_s16d                   c 	 samples 0, channels 4
581395348    	test_f32d_s16d                   c 	 samples 0, channels 6
543478260    	test_f32d_s16d                   c 	 samples 0, channels 8
581395348    	test_f32d_s16d                   c 	 samples 0, channels 11
301204819    	test_f32d_s16d                   c 	 samples 1, channels 1
220264317    	test_f32d_s16d                   c 	 samples 1, channels 2
139664804    	test_f32d_s16d                   c 	 samples 1, channels 4
98135426     	test_f32d_s16d                   c 	 samples 1, channels 6
80906148     	test_f32d_s16d                   c 	 samples 1, channels 8
61236987     	test_f32d_s16d                   c 	 samples 1, channels 11
8710042      	test_f32d_s16d                   c 	 samples 12, channels 11
9148293      	test_f32d_s16d                   c 	 samples 16, channels 8
9065361      	test_f32d_s16d                   c 	 samples 22, channels 6
7976389      	test_f32d_s16d                   c 	 samples 32, channels 4
2122691      	test_f32d_s16d                   c 	 samples 47, channels 11
8908685      	test_f32d_s16d                   c 	 samples 64, channels 2
2196981      	test_f32d_s16d                   c 	 samples 65, channels 8
2274381      	test_f32d_s16d                   c 	 samples 86, channels 6
9382623      	test_f32d_s16d                   c 	 samples 128, channels 1
2348575      	test_f32d_s16d                   c 	 samples 129, channels 4
2430783      	test_f32d_s16d                   c 	 samples 257, channels 2
310120       	test_f32d_s16d                   c 	 samples 373, channels 11
311702       	test_f32d_s16d                   c 	 samples 512, channels 8
2470416      	test_f32d_s16d                   c 	 samples 513, channels 1
284817       	test_f32d_s16d                   c 	 samples 683, channels 6
314354       	test_f32d_s16d                   c 	 samples 1024, channels 4
308374       	test_f32d_s16d                   c 	 samples 2048, channels 2
274095       	test_f32d_s16d                   c 	 samples 4096, channels 1
487804878    	test_f32d_s24                    c 	 samples 0, channels 1
520833333    	test_f32d_s24                    c 	 samples 0, channels 2
581395348    	test_f32d_s24                    c 	 samples 0, channels 4
609756097    	test_f32d_s24                    c 	 samples 0, channels 6
602409638    	test_f32d_s24                    c 	 samples 0, channels 8
606060606    	test_f32d_s24                    c 	 samples 0, channels 11
225733634    	test_f32d_s24                    c 	 samples 1, channels 1
160513643    	test_f32d_s24                    c 	 samples 1, channels 2
130378096    	test_f32d_s24                    c 	 samples 1, channels 4
90171325     	test_f32d_s24                    c 	 samples 1, channels 6
77339520     	test_f32d_s24                    c 	 samples 1, channels 8
67934782     	test_f32d_s24                    c 	 samples 1, channels 11
6905600      	test_f32d_s24                    c 	 samples 12, channels 11
7136230      	test_f32d_s24                    c 	 samples 16, channels 8
6789788      	test_f32d_s24                    c 	 samples 22, channels 6
6734460      	test_f32d_s24                    c 	 samples 32, channels 4
1055564      	test_f32d_s24                    c 	 samples 47, channels 11
5398402      	test_f32d_s24                    c 	 samples 64, channels 2
1787022      	test_f32d_s24                    c 	 samples 65, channels 8
1785172      	test_f32d_s24                    c 	 samples 86, channels 6
4533091      	test_f32d_s24                    c 	 samples 128, channels 1
1271310      	test_f32d_s24                    c 	 samples 129, channels 4
1411910      	test_f32d_s24                    c 	 samples 257, channels 2
190633       	test_f32d_s24                    c 	 samples 373, channels 11
229204       	test_f32d_s24                    c 	 samples 512, channels 8
1165827      	test_f32d_s24                    c 	 samples 513, channels 1
215670       	test_f32d_s24                    c 	 samples 683, channels 6
175546       	test_f32d_s24                    c 	 samples 1024, channels 4
150271       	test_f32d_s24                    c 	 samples 2048, channels 2
109352       	test_f32d_s24                    c 	 samples 4096, channels 1
487804878    	test_f32d_s24_32                 c 	 samples 0, channels 1
512820512    	test_f32d_s24_32                 c 	 samples 0, channels 2
602409638    	test_f32d_s24_32                 c 	 samples 0, channels 4
598802395    	test_f32d_s24_32                 c 	 samples 0, channels 6
598802395    	test_f32d_s24_32                 c 	 samples 0, channels 8
598802395    	test_f32d_s24_32                 c 	 samples 0, channels 11
289017341    	test_f32d_s24_32                 c 	 samples 1, channels 1
220750551    	test_f32d_s24_32                 c 	 samples 1, channels 2
153609831    	test_f32d_s24_32                 c 	 samples 1, channels 4
116414435    	test_f32d_s24_32                 c 	 samples 1, channels 6
96899224     	test_f32d_s24_32                 c 	 samples 1, channels 8
80256821     	test_f32d_s24_32                 c 	 samples 1, channels 11
8291186      	test_f32d_s24_32                 c 	 samples 12, channels 11
8337502      	test_f32d_s24_32                 c 	 samples 16, channels 8
7351319      	test_f32d_s24_32                 c 	 samples 22, channels 6
7114399      	test_f32d_s24_32                 c 	 samples 32, channels 4
2149936      	test_f32d_s24_32                 c 	 samples 47, channels 11
6412722      	test_f32d_s24_32                 c 	 samples 64, channels 2
2066585      	test_f32d_s24_32                 c 	 samples 65, channels 8
2023963      	test_f32d_s24_32                 c 	 samples 86, channels 6
5546004      	test_f32d_s24_32                 c 	 samples 128, channels 1
1848394      	test_f32d_s24_32                 c 	 samples 129, channels 4
1674452      	test_f32d_s24_32                 c 	 samples 257, channels 2
221606       	test_f32d_s24_32                 c 	 samples 373, channels 11
145875       	test_f32d_s24_32                 c 	 samples 512, channels 8
1450010      	test_f32d_s24_32                 c 	 samples 513, channels 1
257905       	test_f32d_s24_32                 c 	 samples 683, channels 6
208612       	test_f32d_s24_32                 c 	 samples 1024, channels 4
184339       	test_f32d_s24_32                 c 	 samples 2048, channels 2
156750       	test_f32d_s24_32                 c 	 samples 4096, channels 1
515463917    	test_f32d_s24_32d                c 	 samples 0, channels 1
520833333    	test_f32d_s24_32d                c 	 samples 0, channels 2
507614213    	test_f32d_s24_32d                c 	 samples 0, channels 4
581395348    	test_f32d_s24_32d                c 	 samples 0, channels 6
578034682    	test_f32d_s24_32d                c 	 samples 0, channels 8
581395348    	test_f32d_s24_32d                c 	 samples 0, channels 11
303030303    	test_f32d_s24_32d                c 	 samples 1, channels 1
216919739    	test_f32d_s24_32d                c 	 samples 1, channels 2
139470013    	test_f32d_s24_32d                c 	 samples 1, channels 4
97465886     	test_f32d_s24_32d                c 	 samples 1, channels 6
79239302     	test_f32d_s24_32d                c 	 samples 1, channels 8
60901339     	test_f32d_s24_32d                c 	 samples 1, channels 11
8716116      	test_f32d_s24_32d                c 	 samples 12, channels 11
9151642      	test_f32d_s24_32d                c 	 samples 16, channels 8
9019572      	test_f32d_s24_32d                c 	 samples 22, channels 6
7920164      	test_f32d_s24_32d                c 	 samples 32, channels 4
805581       	test_f32d_s24_32d                c 	 samples 47, channels 11
8844078      	test_f32d_s24_32d                c 	 samples 64, channels 2
1720134      	test_f32d_s24_32d                c 	 samples 65, channels 8
2284304      	test_f32d_s24_32d                c 	 samples 86, channels 6
9344921      	test_f32d_s24_32d                c 	 samples 128, channels 1
2351723      	test_f32d_s24_32d                c 	 samples 129, channels 4
2433682      	test_f32d_s24_32d                c 	 samples 257, channels 2
267381       	test_f32d_s24_32d                c 	 samples 373, channels 11
295518       	test_f32d_s24_32d                c 	 samples 512, channels 8
2480650      	test_f32d_s24_32d                c 	 samples 513, channels 1
292311       	test_f32d_s24_32d                c 	 samples 683, channels 6
256974       	test_f32d_s24_32d                c 	 samples 1024, channels 4
315415       	test_f32d_s24_32d                c 	 samples 2048, channels 2
315860       	test_f32d_s24_32d                c 	 samples 4096, channels 1
357142857    	test_f32d_s24d                   c 	 samples 0, channels 1
529100529    	test_f32d_s24d                   c 	 samples 0, channels 2
561797752    	test_f32d_s24d                   c 	 samples 0, channels 4
581395348    	test_f32d_s24d                   c 	 samples 0, channels 6
584795321    	test_f32d_s24d                   c 	 samples 0, channels 8
578034682    	test_f32d_s24d                   c 	 samples 0, channels 11
233644859    	test_f32d_s24d                   c 	 samples 1, channels 1
168350168    	test_f32d_s24d                   c 	 samples 1, channels 2
115473441    	test_f32d_s24d                   c 	 samples 1, channels 4
81566068     	test_f32d_s24d                   c 	 samples 1, channels 6
72306579     	test_f32d_s24d                   c 	 samples 1, channels 8
54674685     	test_f32d_s24d                   c 	 samples 1, channels 11
7522756      	test_f32d_s24d                   c 	 samples 12, channels 11
7759757      	test_f32d_s24d                   c 	 samples 16, channels 8
7627183      	test_f32d_s24d                   c 	 samples 22, channels 6
6708257      	test_f32d_s24d                   c 	 samples 32, channels 4
712590       	test_f32d_s24d                   c 	 samples 47, channels 11
7510890      	test_f32d_s24d                   c 	 samples 64, channels 2
1584283      	test_f32d_s24d                   c 	 samples 65, channels 8
707178       	test_f32d_s24d                   c 	 samples 86, channels 6
7927699      	test_f32d_s24d                   c 	 samples 128, channels 1
1684749      	test_f32d_s24d                   c 	 samples 129, channels 4
2059732      	test_f32d_s24d                   c 	 samples 257, channels 2
252825       	test_f32d_s24d                   c 	 samples 373, channels 11
192625       	test_f32d_s24d                   c 	 samples 512, channels 8
2100884      	test_f32d_s24d                   c 	 samples 513, channels 1
239490       	test_f32d_s24d                   c 	 samples 683, channels 6
223733       	test_f32d_s24d                   c 	 samples 1024, channels 4
227484       	test_f32d_s24d                   c 	 samples 2048, channels 2
260220       	test_f32d_s24d                   c 	 samples 4096, channels 1
478468899    	test_f32d_s32                    c 	 samples 0, channels 1
127388535    	test_f32d_s32                    sse2 	 samples 0, channels 1
53304904     	test_f32d_s32                    avx2 	 samples 0, channels 1
529100529    	test_f32d_s32                    c 	 samples 0, channels 2
165289256    	test_f32d_s32                    sse2 	 samples 0, channels 2
50735667     	test_f32d_s32                    avx2 	 samples 0, channels 2
584795321    	test_f32d_s32                    c 	 samples 0, channels 4
143678160    	test_f32d_s32                    sse2 	 samples 0, channels 4
43840420     	test_f32d_s32                    avx2 	 samples 0, channels 4
609756097    	test_f32d_s32                    c 	 samples 0, channels 6
111111111    	test_f32d_s32                    sse2 	 samples 0, channels 6
32175032     	test_f32d_s32                    avx2 	 samples 0, channels 6
609756097    	test_f32d_s32                    c 	 samples 0, channels 8
115340253    	test_f32d_s32                    sse2 	 samples 0, channels 8
34650034     	test_f32d_s32                    avx2 	 samples 0, channels 8
602409638    	test_f32d_s32                    c 	 samples 0, channels 11
86730268     	test_f32d_s32                    sse2 	 samples 0, channels 11
75244544     	test_f32d_s32                    avx2 	 samples 0, channels 11
294985250    	test_f32d_s32                    c 	 samples 1, channels 1
176056338    	test_f32d_s32                    sse2 	 samples 1, channels 1
154798761    	test_f32d_s32                    avx2 	 samples 1, channels 1
224719101    	test_f32d_s32                    c 	 samples 1, channels 2
140845070    	test_f32d_s32                    sse2 	 samples 1, channels 2
121359223    	test_f32d_s32                    avx2 	 samples 1, channels 2
151515151    	test_f32d_s32                    c 	 samples 1, channels 4
109769484    	test_f32d_s32                    sse2 	 samples 1, channels 4
91074681     	test_f32d_s32                    avx2 	 samples 1, channels 4
117647058    	test_f32d_s32                    c 	 samples 1, channels 6
80710250     	test_f32d_s32                    sse2 	 samples 1, channels 6
70521861     	test_f32d_s32                    avx2 	 samples 1, channels 6
98619329     	test_f32d_s32                    c 	 samples 1, channels 8
87108013     	test_f32d_s32                    sse2 	 samples 1, channels 8
69396252     	test_f32d_s32                    avx2 	 samples 1, channels 8
78740157     	test_f32d_s32                    c 	 samples 1, channels 11
57306590     	test_f32d_s32                    sse2 	 samples 1, channels 11
47326076     	test_f32d_s32                    avx2 	 samples 1, channels 11
24324981     	test_f32d_s32                    sse2 	 samples 12, channels 11
8310479      	test_f32d_s32                    c 	 samples 12, channels 11
7124029      	test_f32d_s32                    avx2 	 samples 12, channels 11
33647375     	test_f32d_s32                    avx2 	 samples 16, channels 8
28546959     	test_f32d_s32                    sse2 	 samples 16, channels 8
8306337      	test_f32d_s32                    c 	 samples 16, channels 8
19297568     	test_f32d_s32                    sse2 	 samples 22, channels 6
15135462     	test_f32d_s32                    avx2 	 samples 22, channels 6
7811889      	test_f32d_s32                    c 	 samples 22, channels 6
40567951     	test_f32d_s32                    avx2 	 samples 32, channels 4
31036623     	test_f32d_s32                    sse2 	 samples 32, channels 4
7120985      	test_f32d_s32                    c 	 samples 32, channels 4
5151983      	test_f32d_s32                    sse2 	 samples 47, channels 11
4633705      	test_f32d_s32                    avx2 	 samples 47, channels 11
2147904      	test_f32d_s32                    c 	 samples 47, channels 11
31665611     	test_f32d_s32                    sse2 	 samples 64, channels 2
26709401     	test_f32d_s32                    avx2 	 samples 64, channels 2
6420545      	test_f32d_s32                    c 	 samples 64, channels 2
6975446      	test_f32d_s32                    sse2 	 samples 65, channels 8
5990176      	test_f32d_s32                    avx2 	 samples 65, channels 8
2065518      	test_f32d_s32                    c 	 samples 65, channels 8
6056568      	test_f32d_s32                    sse2 	 samples 86, channels 6
5633485      	test_f32d_s32                    avx2 	 samples 86, channels 6
1544759      	test_f32d_s32                    c 	 samples 86, channels 6
22271714     	test_f32d_s32                    sse2 	 samples 128, channels 1
20802995     	test_f32d_s32                    avx2 	 samples 128, channels 1
5562972      	test_f32d_s32                    c 	 samples 128, channels 1
7497938      	test_f32d_s32                    sse2 	 samples 129, channels 4
6492241      	test_f32d_s32                    avx2 	 samples 129, channels 4
1843725      	test_f32d_s32                    c 	 samples 129, channels 4
5010773      	test_f32d_s32                    sse2 	 samples 257, channels 2
4143360      	test_f32d_s32                    avx2 	 samples 257, channels 2
1672968      	test_f32d_s32                    c 	 samples 257, channels 2
773502       	test_f32d_s32                    sse2 	 samples 373, channels 11
710636       	test_f32d_s32                    avx2 	 samples 373, channels 11
274423       	test_f32d_s32                    c 	 samples 373, channels 11
2341646      	test_f32d_s32                    avx2 	 samples 512, channels 8
1439490      	test_f32d_s32                    sse2 	 samples 512, channels 8
193106       	test_f32d_s32                    c 	 samples 512, channels 8
7087674      	test_f32d_s32                    sse2 	 samples 513, channels 1
3441274      	test_f32d_s32                    avx2 	 samples 513, channels 1
586262       	test_f32d_s32                    c 	 samples 513, channels 1
798192       	test_f32d_s32                    avx2 	 samples 683, channels 6
663719       	test_f32d_s32                    sse2 	 samples 683, channels 6
219602       	test_f32d_s32                    c 	 samples 683, channels 6
2214545      	test_f32d_s32                    avx2 	 samples 1024, channels 4
1470372      	test_f32d_s32                    sse2 	 samples 1024, channels 4
174149       	test_f32d_s32                    c 	 samples 1024, channels 4
1587226      	test_f32d_s32                    avx2 	 samples 2048, channels 2
1301812      	test_f32d_s32                    sse2 	 samples 2048, channels 2
174096       	test_f32d_s32                    c 	 samples 2048, channels 2
961251       	test_f32d_s32                    sse2 	 samples 4096, channels 1
917448       	test_f32d_s32                    avx2 	 samples 4096, channels 1
183229       	test_f32d_s32                    c 	 samples 4096, channels 1
495049504    	test_f32d_s32d                   c 	 samples 0, channels 1
588235294    	test_f32d_s32d                   c 	 samples 0, channels 2
595238095    	test_f32d_s32d                   c 	 samples 0, channels 4
598802395    	test_f32d_s32d                   c 	 samples 0, channels 6
595238095    	test_f32d_s32d                   c 	 samples 0, channels 8
598802395    	test_f32d_s32d                   c 	 samples 0, channels 11
296735905    	test_f32d_s32d                   c 	 samples 1, channels 1
215982721    	test_f32d_s32d                   c 	 samples 1, channels 2
135317997    	test_f32d_s32d                   c 	 samples 1, channels 4
98039215     	test_f32d_s32d                   c 	 samples 1, channels 6
79681274     	test_f32d_s32d                   c 	 samples 1, channels 8
60938452     	test_f32d_s32d                   c 	 samples 1, channels 11
6060973      	test_f32d_s32d                   c 	 samples 12, channels 11
9162543      	test_f32d_s32d                   c 	 samples 16, channels 8
9041591      	test_f32d_s32d                   c 	 samples 22, channels 6
7995522      	test_f32d_s32d                   c 	 samples 32, channels 4
2129607      	test_f32d_s32d                   c 	 samples 47, channels 11
8884150      	test_f32d_s32d                   c 	 samples 64, channels 2
2213907      	test_f32d_s32d                   c 	 samples 65, channels 8
2282635      	test_f32d_s32d                   c 	 samples 86, channels 6
9432182      	test_f32d_s32d                   c 	 samples 128, channels 1
2357378      	test_f32d_s32d                   c 	 samples 129, channels 4
2430783      	test_f32d_s32d                   c 	 samples 257, channels 2
309178       	test_f32d_s32d                   c 	 samples 373, channels 11
269560       	test_f32d_s32d                   c 	 samples 512, channels 8
1878533      	test_f32d_s32d                   c 	 samples 513, channels 1
312526       	test_f32d_s32d                   c 	 samples 683, channels 6
306068       	test_f32d_s32d                   c 	 samples 1024, channels 4
260226       	test_f32d_s32d                   c 	 samples 2048, channels 2
315516       	test_f32d_s32d                   c 	 samples 4096, channels 1
485436893    	test_f32d_u8                     c 	 samples 0, channels 1
526315789    	test_f32d_u8                     c 	 samples 0, channels 2
609756097    	test_f32d_u8                     c 	 samples 0, channels 4
606060606    	test_f32d_u8                     c 	 samples 0, channels 6
598802395    	test_f32d_u8                     c 	 samples 0, channels 8
606060606    	test_f32d_u8                     c 	 samples 0, channels 11
263852242    	test_f32d_u8                     c 	 samples 1, channels 1
192678227    	test_f32d_u8                     c 	 samples 1, channels 2
135869565    	test_f32d_u8                     c 	 samples 1, channels 4
107991360    	test_f32d_u8                     c 	 samples 1, channels 6
89445438     	test_f32d_u8                     c 	 samples 1, channels 8
66225165     	test_f32d_u8                     c 	 samples 1, channels 11
7304068      	test_f32d_u8                     c 	 samples 12, channels 11
7382253      	test_f32d_u8                     c 	 samples 16, channels 8
6920894      	test_f32d_u8                     c 	 samples 22, channels 6
6782419      	test_f32d_u8                     c 	 samples 32, channels 4
551474       	test_f32d_u8                     c 	 samples 47, channels 11
6065384      	test_f32d_u8                     c 	 samples 64, channels 2
852805       	test_f32d_u8                     c 	 samples 65, channels 8
267832       	test_f32d_u8                     c 	 samples 86, channels 6
4937783      	test_f32d_u8                     c 	 samples 128, channels 1
564101       	test_f32d_u8                     c 	 samples 129, channels 4
1387097      	test_f32d_u8                     c 	 samples 257, channels 2
198528       	test_f32d_u8                     c 	 samples 373, channels 11
197470       	test_f32d_u8                     c 	 samples 512, channels 8
1160483      	test_f32d_u8                     c 	 samples 513, channels 1
229409       	test_f32d_u8                     c 	 samples 683, channels 6
166749       	test_f32d_u8                     c 	 samples 1024, channels 4
129090       	test_f32d_u8                     c 	 samples 2048, channels 2
79596        	test_f32d_u8                     c 	 samples 4096, channels 1
497512437    	test_f32d_u8d                    c 	 samples 0, channels 1
520833333    	test_f32d_u8d                    c 	 samples 0, channels 2
591715976    	test_f32d_u8d                    c 	 samples 0, channels 4
602409638    	test_f32d_u8d                    c 	 samples 0, channels 6
602409638    	test_f32d_u8d                    c 	 samples 0, channels 8
602409638    	test_f32d_u8d                    c 	 samples 0, channels 11
273224043    	test_f32d_u8d                    c 	 samples 1, channels 1
193050193    	test_f32d_u8d                    c 	 samples 1, channels 2
126262626    	test_f32d_u8d                    c 	 samples 1, channels 4
88888888     	test_f32d_u8d                    c 	 samples 1, channels 6
72046109     	test_f32d_u8d                    c 	 samples 1, channels 8
56850483     	test_f32d_u8d                    c 	 samples 1, channels 11
5434191      	test_f32d_u8d                    c 	 samples 12, channels 11
1258004      	test_f32d_u8d                    c 	 samples 16, channels 8
3823214      	test_f32d_u8d                    c 	 samples 22, channels 6
7065639      	test_f32d_u8d                    c 	 samples 32, channels 4
1873466      	test_f32d_u8d                    c 	 samples 47, channels 11
7675775      	test_f32d_u8d                    c 	 samples 64, channels 2
1903166      	test_f32d_u8d                    c 	 samples 65, channels 8
1947078      	test_f32d_u8d                    c 	 samples 86, channels 6
7914523      	test_f32d_u8d                    c 	 samples 128, channels 1
1982946      	test_f32d_u8d                    c 	 samples 129, channels 4
526102       	test_f32d_u8d                    c 	 samples 257, channels 2
228442       	test_f32d_u8d                    c 	 samples 373, channels 11
180576       	test_f32d_u8d                    c 	 samples 512, channels 8
699026       	test_f32d_u8d                    c 	 samples 513, channels 1
218739       	test_f32d_u8d                    c 	 samples 683, channels 6
194030       	test_f32d_u8d                    c 	 samples 1024, channels 4
258425       	test_f32d_u8d                    c 	 samples 2048, channels 2
230369       	test_f32d_u8d                    c 	 samples 4096, channels 1
186567164    	test_s16_f32                     c 	 samples 0, channels 1
502512562    	test_s16_f32                     c 	 samples 0, channels 2
558659217    	test_s16_f32                     c 	 samples 0, channels 4
606060606    	test_s16_f32                     c 	 samples 0, channels 6
558659217    	test_s16_f32                     c 	 samples 0, channels 8
606060606    	test_s16_f32                     c 	 samples 0, channels 11
347222222    	test_s16_f32                     c 	 samples 1, channels 1
309597523    	test_s16_f32                     c 	 samples 1, channels 2
221729490    	test_s16_f32                     c 	 samples 1, channels 4
178571428    	test_s16_f32                     c 	 samples 1, channels 6
236966824    	test_s16_f32                     c 	 samples 1, channels 8
156739811    	test_s16_f32                     c 	 samples 1, channels 11
49554013     	test_s16_f32                     c 	 samples 12, channels 11
51733057     	test_s16_f32                     c 	 samples 16, channels 8
49043648     	test_s16_f32                     c 	 samples 22, channels 6
52002080     	test_s16_f32                     c 	 samples 32, channels 4
15708451     	test_s16_f32                     c 	 samples 47, channels 11
52854122     	test_s16_f32                     c 	 samples 64, channels 2
16046213     	test_s16_f32                     c 	 samples 65, channels 8
15982100     	test_s16_f32                     c 	 samples 86, channels 6
49850448     	test_s16_f32                     c 	 samples 128, channels 1
15931177     	test_s16_f32                     c 	 samples 129, channels 4
15076134     	test_s16_f32                     c 	 samples 257, channels 2
2332796      	test_s16_f32                     c 	 samples 373, channels 11
2365576      	test_s16_f32                     c 	 samples 512, channels 8
12898232     	test_s16_f32                     c 	 samples 513, channels 1
890281       	test_s16_f32                     c 	 samples 683, channels 6
2375409      	test_s16_f32                     c 	 samples 1024, channels 4
2376708      	test_s16_f32                     c 	 samples 2048, channels 2
2373661      	test_s16_f32                     c 	 samples 4096, channels 1
495049504    	test_s16_f32d                    c 	 samples 0, channels 1
235849056    	test_s16_f32d                    sse2 	 samples 0, channels 1
79302141     	test_s16_f32d                    avx2 	 samples 0, channels 1
523560209    	test_s16_f32d                    c 	 samples 0, channels 2
156985871    	test_s16_f32d                    sse2 	 samples 0, channels 2
47080979     	test_s16_f32d                    avx2 	 samples 0, channels 2
588235294    	test_s16_f32d                    c 	 samples 0, channels 4
120918984    	test_s16_f32d                    sse2 	 samples 0, channels 4
32509752     	test_s16_f32d                    avx2 	 samples 0, channels 4
598802395    	test_s16_f32d                    c 	 samples 0, channels 6
94428706     	test_s16_f32d                    sse2 	 samples 0, channels 6
23832221     	test_s16_f32d                    avx2 	 samples 0, channels 6
602409638    	test_s16_f32d                    c 	 samples 0, channels 8
75642965     	test_s16_f32d                    sse2 	 samples 0, channels 8
41459369     	test_s16_f32d                    avx2 	 samples 0, channels 8
602409638    	test_s16_f32d                    c 	 samples 0, channels 11
38417210     	test_s16_f32d                    sse2 	 samples 0, channels 11
26191723     	test_s16_f32d                    avx2 	 samples 0, channels 11
338983050    	test_s16_f32d                    c 	 samples 1, channels 1
276243093    	test_s16_f32d                    sse2 	 samples 1, channels 1
272479564    	test_s16_f32d                    avx2 	 samples 1, channels 1
284090909    	test_s16_f32d                    c 	 samples 1, channels 2
116959064    	test_s16_f32d                    sse2 	 samples 1, channels 2
93196644     	test_s16_f32d                    avx2 	 samples 1, channels 2
196078431    	test_s16_f32d                    c 	 samples 1, channels 4
81234768     	test_s16_f32d                    sse2 	 samples 1, channels 4
69735006     	test_s16_f32d                    avx2 	 samples 1, channels 4
152905198    	test_s16_f32d                    c 	 samples 1, channels 6
64102564     	test_s16_f32d                    sse2 	 samples 1, channels 6
53333333     	test_s16_f32d                    avx2 	 samples 1, channels 6
130378096    	test_s16_f32d                    c 	 samples 1, channels 8
49455984     	test_s16_f32d                    sse2 	 samples 1, channels 8
41356492     	test_s16_f32d                    avx2 	 samples 1, channels 8
107758620    	test_s16_f32d                    c 	 samples 1, channels 11
36886757     	test_s16_f32d                    sse2 	 samples 1, channels 11
31456432     	test_s16_f32d                    avx2 	 samples 1, channels 11
19872813     	test_s16_f32d                    sse2 	 samples 12, channels 11
11646866     	test_s16_f32d                    c 	 samples 12, channels 11
11431184     	test_s16_f32d                    avx2 	 samples 12, channels 11
21204410     	test_s16_f32d                    sse2 	 samples 16, channels 8
19142419     	test_s16_f32d                    avx2 	 samples 16, channels 8
11837121     	test_s16_f32d                    c 	 samples 16, channels 8
13706140     	test_s16_f32d                    sse2 	 samples 22, channels 6
11212019     	test_s16_f32d                    avx2 	 samples 22, channels 6
10402579     	test_s16_f32d                    c 	 samples 22, channels 6
22286605     	test_s16_f32d                    sse2 	 samples 32, channels 4
19516003     	test_s16_f32d                    avx2 	 samples 32, channels 4
10080645     	test_s16_f32d                    c 	 samples 32, channels 4
2981870      	test_s16_f32d                    c 	 samples 47, channels 11
2815156      	test_s16_f32d                    sse2 	 samples 47, channels 11
2566537      	test_s16_f32d                    avx2 	 samples 47, channels 11
21857923     	test_s16_f32d                    sse2 	 samples 64, channels 2
19876764     	test_s16_f32d                    avx2 	 samples 64, channels 2
9410878      	test_s16_f32d                    c 	 samples 64, channels 2
3324468      	test_s16_f32d                    sse2 	 samples 65, channels 8
2926115      	test_s16_f32d                    c 	 samples 65, channels 8
2526273      	test_s16_f32d                    avx2 	 samples 65, channels 8
3845858      	test_s16_f32d                    sse2 	 samples 86, channels 6
3041177      	test_s16_f32d                    avx2 	 samples 86, channels 6
2886502      	test_s16_f32d                    c 	 samples 86, channels 6
19440124     	test_s16_f32d                    sse2 	 samples 128, channels 1
19098548     	test_s16_f32d                    avx2 	 samples 128, channels 1
7017543      	test_s16_f32d                    c 	 samples 128, channels 1
3192848      	test_s16_f32d                    sse2 	 samples 129, channels 4
2761896      	test_s16_f32d                    c 	 samples 129, channels 4
1416290      	test_s16_f32d                    avx2 	 samples 129, channels 4
3698772      	test_s16_f32d                    sse2 	 samples 257, channels 2
3508156      	test_s16_f32d                    avx2 	 samples 257, channels 2
2519716      	test_s16_f32d                    c 	 samples 257, channels 2
427961       	test_s16_f32d                    sse2 	 samples 373, channels 11
365680       	test_s16_f32d                    c 	 samples 373, channels 11
307198       	test_s16_f32d                    avx2 	 samples 373, channels 11
583723       	test_s16_f32d                    sse2 	 samples 512, channels 8
422598       	test_s16_f32d                    avx2 	 samples 512, channels 8
340359       	test_s16_f32d                    c 	 samples 512, channels 8
4600874      	test_s16_f32d                    sse2 	 samples 513, channels 1
4375218      	test_s16_f32d                    avx2 	 samples 513, channels 1
1461048      	test_s16_f32d                    c 	 samples 513, channels 1
442916       	test_s16_f32d                    sse2 	 samples 683, channels 6
407423       	test_s16_f32d                    avx2 	 samples 683, channels 6
371370       	test_s16_f32d                    c 	 samples 683, channels 6
543336       	test_s16_f32d                    avx2 	 samples 1024, channels 4
492297       	test_s16_f32d                    sse2 	 samples 1024, channels 4
358357       	test_s16_f32d                    c 	 samples 1024, channels 4
574858       	test_s16_f32d                    sse2 	 samples 2048, channels 2
540952       	test_s16_f32d                    avx2 	 samples 2048, channels 2
290072       	test_s16_f32d                    c 	 samples 2048, channels 2
566742       	test_s16_f32d                    sse2 	 samples 4096, channels 1
537689       	test_s16_f32d                    avx2 	 samples 4096, channels 1
230407       	test_s16_f32d                    c 	 samples 4096, channels 1
267379679    	test_s16_f32d_2                  avx2 	 samples 0, channels 2
235294117    	test_s16_f32d_2                  sse2 	 samples 0, channels 2
288184438    	test_s16_f32d_2                  avx2 	 samples 1, channels 2
280112044    	test_s16_f32d_2                  sse2 	 samples 1, channels 2
101936799    	test_s16_f32d_2                  avx2 	 samples 64, channels 2
55959709     	test_s16_f32d_2                  sse2 	 samples 64, channels 2
4665920      	test_s16_f32d_2                  avx2 	 samples 257, channels 2
4054985      	test_s16_f32d_2                  sse2 	 samples 257, channels 2
3649235      	test_s16_f32d_2                  avx2 	 samples 2048, channels 2
1841247      	test_s16_f32d_2                  sse2 	 samples 2048, channels 2
515463917    	test_s16d_f32                    c 	 samples 0, channels 1
515463917    	test_s16d_f32                    c 	 samples 0, channels 2
546448087    	test_s16d_f32                    c 	 samples 0, channels 4
568181818    	test_s16d_f32                    c 	 samples 0, channels 6
564971751    	test_s16d_f32                    c 	 samples 0, channels 8
534759358    	test_s16d_f32                    c 	 samples 0, channels 11
340136054    	test_s16d_f32                    c 	 samples 1, channels 1
279329608    	test_s16d_f32                    c 	 samples 1, channels 2
201612903    	test_s16d_f32                    c 	 samples 1, channels 4
156494522    	test_s16d_f32                    c 	 samples 1, channels 6
136986301    	test_s16d_f32                    c 	 samples 1, channels 8
110375275    	test_s16d_f32                    c 	 samples 1, channels 11
11642798     	test_s16d_f32                    c 	 samples 12, channels 11
11848341     	test_s16d_f32                    c 	 samples 16, channels 8
10279605     	test_s16d_f32                    c 	 samples 22, channels 6
1715795      	test_s16d_f32                    c 	 samples 32, channels 4
1576590      	test_s16d_f32                    c 	 samples 47, channels 11
8647526      	test_s16d_f32                    c 	 samples 64, channels 2
2704530      	test_s16d_f32                    c 	 samples 65, channels 8
2872160      	test_s16d_f32                    c 	 samples 86, channels 6
6176270      	test_s16d_f32                    c 	 samples 128, channels 1
2653012      	test_s16d_f32                    c 	 samples 129, channels 4
1915158      	test_s16d_f32                    c 	 samples 257, channels 2
338849       	test_s16d_f32                    c 	 samples 373, channels 11
368811       	test_s16d_f32                    c 	 samples 512, channels 8
840025       	test_s16d_f32                    c 	 samples 513, channels 1
311643       	test_s16d_f32                    c 	 samples 683, channels 6
223029       	test_s16d_f32                    c 	 samples 1024, channels 4
240667       	test_s16d_f32                    c 	 samples 2048, channels 2
145357       	test_s16d_f32                    c 	 samples 4096, channels 1
277777777    	test_s16d_f32d                   c 	 samples 0, channels 1
448430493    	test_s16d_f32d                   c 	 samples 0, channels 2
467289719    	test_s16d_f32d                   c 	 samples 0, channels 4
485436893    	test_s16d_f32d                   c 	 samples 0, channels 6
485436893    	test_s16d_f32d                   c 	 samples 0, channels 8
330033003    	test_s16d_f32d                   c 	 samples 0, channels 11
219298245    	test_s16d_f32d                   c 	 samples 1, channels 1
177304964    	test_s16d_f32d                   c 	 samples 1, channels 2
127551020    	test_s16d_f32d                   c 	 samples 1, channels 4
97751710     	test_s16d_f32d                   c 	 samples 1, channels 6
79239302     	test_s16d_f32d                   c 	 samples 1, channels 8
61957868     	test_s16d_f32d                   c 	 samples 1, channels 11
21003990     	test_s16d_f32d                   c 	 samples 12, channels 11
30441400     	test_s16d_f32d                   c 	 samples 16, channels 8
22286605     	test_s16d_f32d                   c 	 samples 22, channels 6
44523597     	test_s16d_f32d                   c 	 samples 32, channels 4
8700948      	test_s16d_f32d                   c 	 samples 47, channels 11
48947626     	test_s16d_f32d                   c 	 samples 64, channels 2
11594202     	test_s16d_f32d                   c 	 samples 65, channels 8
10814318     	test_s16d_f32d                   c 	 samples 86, channels 6
50581689     	test_s16d_f32d                   c 	 samples 128, channels 1
13144058     	test_s16d_f32d                   c 	 samples 129, channels 4
12845215     	test_s16d_f32d                   c 	 samples 257, channels 2
1623218      	test_s16d_f32d                   c 	 samples 373, channels 11
2057232      	test_s16d_f32d                   c 	 samples 512, channels 8
13999720     	test_s16d_f32d                   c 	 samples 513, channels 1
2094284      	test_s16d_f32d                   c 	 samples 683, channels 6
2230450      	test_s16d_f32d                   c 	 samples 1024, channels 4
2322394      	test_s16d_f32d                   c 	 samples 2048, channels 2
2366471      	test_s16d_f32d                   c 	 samples 4096, channels 1
219780219    	test_s24_32_f32                  c 	 samples 0, channels 1
512820512    	test_s24_32_f32                  c 	 samples 0, channels 2
584795321    	test_s24_32_f32                  c 	 samples 0, channels 4
602409638    	test_s24_32_f32                  c 	 samples 0, channels 6
564971751    	test_s24_32_f32                  c 	 samples 0, channels 8
564971751    	test_s24_32_f32                  c 	 samples 0, channels 11
332225913    	test_s24_32_f32                  c 	 samples 1, channels 1
284900284    	test_s24_32_f32                  c 	 samples 1, channels 2
296735905    	test_s24_32_f32                  c 	 samples 1, channels 4
226757369    	test_s24_32_f32                  c 	 samples 1, channels 6
245700245    	test_s24_32_f32                  c 	 samples 1, channels 8
170068027    	test_s24_32_f32                  c 	 samples 1, channels 11
35460992     	test_s24_32_f32                  c 	 samples 12, channels 11
36603221     	test_s24_32_f32                  c 	 samples 16, channels 8
35410764     	test_s24_32_f32                  c 	 samples 22, channels 6
36670333     	test_s24_32_f32                  c 	 samples 32, channels 4
14060742     	test_s24_32_f32                  c 	 samples 47, channels 11
36337209     	test_s24_32_f32                  c 	 samples 64, channels 2
14027212     	test_s24_32_f32                  c 	 samples 65, channels 8
14146272     	test_s24_32_f32                  c 	 samples 86, channels 6
36245016     	test_s24_32_f32                  c 	 samples 128, channels 1
6186204      	test_s24_32_f32                  c 	 samples 129, channels 4
13095861     	test_s24_32_f32                  c 	 samples 257, channels 2
2101061      	test_s24_32_f32                  c 	 samples 373, channels 11
2106194      	test_s24_32_f32                  c 	 samples 512, channels 8
13196093     	test_s24_32_f32                  c 	 samples 513, channels 1
2101370      	test_s24_32_f32                  c 	 samples 683, channels 6
2106815      	test_s24_32_f32                  c 	 samples 1024, channels 4
2106061      	test_s24_32_f32                  c 	 samples 2048, channels 2
2104864      	test_s24_32_f32                  c 	 samples 4096, channels 1
467289719    	test_s24_32_f32d                 c 	 samples 0, channels 1
518134715    	test_s24_32_f32d                 c 	 samples 0, channels 2
578034682    	test_s24_32_f32d                 c 	 samples 0, channels 4
602409638    	test_s24_32_f32d                 c 	 samples 0, channels 6
602409638    	test_s24_32_f32d                 c 	 samples 0, channels 8
602409638    	test_s24_32_f32d                 c 	 samples 0, channels 11
333333333    	test_s24_32_f32d                 c 	 samples 1, channels 1
259067357    	test_s24_32_f32d                 c 	 samples 1, channels 2
199203187    	test_s24_32_f32d                 c 	 samples 1, channels 4
154798761    	test_s24_32_f32d                 c 	 samples 1, channels 6
128865979    	test_s24_32_f32d                 c 	 samples 1, channels 8
106723585    	test_s24_32_f32d                 c 	 samples 1, channels 11
11230907     	test_s24_32_f32d                 c 	 samples 12, channels 11
11286681     	test_s24_32_f32d                 c 	 samples 16, channels 8
10472300     	test_s24_32_f32d                 c 	 samples 22, channels 6
9246417      	test_s24_32_f32d                 c 	 samples 32, channels 4
2862622      	test_s24_32_f32d                 c 	 samples 47, channels 11
7955449      	test_s24_32_f32d                 c 	 samples 64, channels 2
2757555      	test_s24_32_f32d                 c 	 samples 65, channels 8
2675298      	test_s24_32_f32d                 c 	 samples 86, channels 6
6807351      	test_s24_32_f32d                 c 	 samples 128, channels 1
2483793      	test_s24_32_f32d                 c 	 samples 129, channels 4
2102297      	test_s24_32_f32d                 c 	 samples 257, channels 2
367157       	test_s24_32_f32d                 c 	 samples 373, channels 11
318548       	test_s24_32_f32d                 c 	 samples 512, channels 8
1806619      	test_s24_32_f32d                 c 	 samples 513, channels 1
343161       	test_s24_32_f32d                 c 	 samples 683, channels 6
322420       	test_s24_32_f32d                 c 	 samples 1024, channels 4
211899       	test_s24_32_f32d                 c 	 samples 2048, channels 2
226813       	test_s24_32_f32d                 c 	 samples 4096, channels 1
465116279    	test_s24_32d_f32                 c 	 samples 0, channels 1
546448087    	test_s24_32d_f32                 c 	 samples 0, channels 2
598802395    	test_s24_32d_f32                 c 	 samples 0, channels 4
606060606    	test_s24_32d_f32                 c 	 samples 0, channels 6
561797752    	test_s24_32d_f32                 c 	 samples 0, channels 8
561797752    	test_s24_32d_f32                 c 	 samples 0, channels 11
327868852    	test_s24_32d_f32                 c 	 samples 1, channels 1
266666666    	test_s24_32d_f32                 c 	 samples 1, channels 2
176056338    	test_s24_32d_f32                 c 	 samples 1, channels 4
147710487    	test_s24_32d_f32                 c 	 samples 1, channels 6
125786163    	test_s24_32d_f32                 c 	 samples 1, channels 8
102354145    	test_s24_32d_f32                 c 	 samples 1, channels 11
11524720     	test_s24_32d_f32                 c 	 samples 12, channels 11
11595547     	test_s24_32d_f32                 c 	 samples 16, channels 8
10958904     	test_s24_32d_f32                 c 	 samples 22, channels 6
9269558      	test_s24_32d_f32                 c 	 samples 32, channels 4
1858010      	test_s24_32d_f32                 c 	 samples 47, channels 11
8528784      	test_s24_32d_f32                 c 	 samples 64, channels 2
2742130      	test_s24_32d_f32                 c 	 samples 65, channels 8
2201721      	test_s24_32d_f32                 c 	 samples 86, channels 6
6900358      	test_s24_32d_f32                 c 	 samples 128, channels 1
2504194      	test_s24_32d_f32                 c 	 samples 129, channels 4
2285818      	test_s24_32d_f32                 c 	 samples 257, channels 2
324106       	test_s24_32d_f32                 c 	 samples 373, channels 11
367008       	test_s24_32d_f32                 c 	 samples 512, channels 8
1820432      	test_s24_32d_f32                 c 	 samples 513, channels 1
312028       	test_s24_32d_f32                 c 	 samples 683, channels 6
212726       	test_s24_32d_f32                 c 	 samples 1024, channels 4
291507       	test_s24_32d_f32                 c 	 samples 2048, channels 2
202240       	test_s24_32d_f32                 c 	 samples 4096, channels 1
446428571    	test_s24_32d_f32d                c 	 samples 0, channels 1
529100529    	test_s24_32d_f32d                c 	 samples 0, channels 2
529100529    	test_s24_32d_f32d                c 	 samples 0, channels 4
578034682    	test_s24_32d_f32d                c 	 samples 0, channels 6
595238095    	test_s24_32d_f32d                c 	 samples 0, channels 8
602409638    	test_s24_32d_f32d                c 	 samples 0, channels 11
219298245    	test_s24_32d_f32d                c 	 samples 1, channels 1
177935943    	test_s24_32d_f32d                c 	 samples 1, channels 2
115473441    	test_s24_32d_f32d                c 	 samples 1, channels 4
86580086     	test_s24_32d_f32d                c 	 samples 1, channels 6
67796610     	test_s24_32d_f32d                c 	 samples 1, channels 8
51867219     	test_s24_32d_f32d                c 	 samples 1, channels 11
26961445     	test_s24_32d_f32d                c 	 samples 12, channels 11
28968713     	test_s24_32d_f32d                c 	 samples 16, channels 8
27746947     	test_s24_32d_f32d                c 	 samples 22, channels 6
40306328     	test_s24_32d_f32d                c 	 samples 32, channels 4
10343400     	test_s24_32d_f32d                c 	 samples 47, channels 11
42408821     	test_s24_32d_f32d                c 	 samples 64, channels 2
11036309     	test_s24_32d_f32d                c 	 samples 65, channels 8
11487650     	test_s24_32d_f32d                c 	 samples 86, channels 6
34710170     	test_s24_32d_f32d                c 	 samples 128, channels 1
9212344      	test_s24_32d_f32d                c 	 samples 129, channels 4
11277771     	test_s24_32d_f32d                c 	 samples 257, channels 2
1044255      	test_s24_32d_f32d                c 	 samples 373, channels 11
1671150      	test_s24_32d_f32d                c 	 samples 512, channels 8
12653422     	test_s24_32d_f32d                c 	 samples 513, channels 1
1712504      	test_s24_32d_f32d                c 	 samples 683, channels 6
1796783      	test_s24_32d_f32d                c 	 samples 1024, channels 4
1863620      	test_s24_32d_f32d                c 	 samples 2048, channels 2
1900129      	test_s24_32d_f32d                c 	 samples 4096, channels 1
247524752    	test_s24_f32                     c 	 samples 0, channels 1
520833333    	test_s24_f32                     c 	 samples 0, channels 2
558659217    	test_s24_f32                     c 	 samples 0, channels 4
602409638    	test_s24_f32                     c 	 samples 0, channels 6
581395348    	test_s24_f32                     c 	 samples 0, channels 8
581395348    	test_s24_f32                     c 	 samples 0, channels 11
165837479    	test_s24_f32                     c 	 samples 1, channels 1
205338809    	test_s24_f32                     c 	 samples 1, channels 2
133511348    	test_s24_f32                     c 	 samples 1, channels 4
104166666    	test_s24_f32                     c 	 samples 1, channels 6
84104289     	test_s24_f32                     c 	 samples 1, channels 8
61012812     	test_s24_f32                     c 	 samples 1, channels 11
12274456     	test_s24_f32                     c 	 samples 12, channels 11
11988970     	test_s24_f32                     c 	 samples 16, channels 8
12309207     	test_s24_f32                     c 	 samples 22, channels 6
11966016     	test_s24_f32                     c 	 samples 32, channels 4
3354579      	test_s24_f32                     c 	 samples 47, channels 11
11994722     	test_s24_f32                     c 	 samples 64, channels 2
3326569      	test_s24_f32                     c 	 samples 65, channels 8
3354128      	test_s24_f32                     c 	 samples 86, channels 6
11940298     	test_s24_f32                     c 	 samples 128, channels 1
3339678      	test_s24_f32                     c 	 samples 129, channels 4
3383636      	test_s24_f32                     c 	 samples 257, channels 2
365994       	test_s24_f32                     c 	 samples 373, channels 11
427963       	test_s24_f32                     c 	 samples 512, channels 8
3400204      	test_s24_f32                     c 	 samples 513, channels 1
302017       	test_s24_f32                     c 	 samples 683, channels 6
372829       	test_s24_f32                     c 	 samples 1024, channels 4
407065       	test_s24_f32                     c 	 samples 2048, channels 2
211780       	test_s24_f32                     c 	 samples 4096, channels 1
342465753    	test_s24_f32d                    sse41 	 samples 0, channels 1
305810397    	test_s24_f32d                    c 	 samples 0, channels 1
130208333    	test_s24_f32d                    ssse3 	 samples 0, channels 1
85034013     	test_s24_f32d                    sse2 	 samples 0, channels 1
57836899     	test_s24_f32d                    avx2 	 samples 0, channels 1
344827586    	test_s24_f32d                    c 	 samples 0, channels 2
179533213    	test_s24_f32d                    avx2 	 samples 0, channels 2
158227848    	test_s24_f32d                    sse41 	 samples 0, channels 2
157728706    	test_s24_f32d                    sse2 	 samples 0, channels 2
147928994    	test_s24_f32d                    ssse3 	 samples 0, channels 2
384615384    	test_s24_f32d                    c 	 samples 0, channels 4
147710487    	test_s24_f32d                    ssse3 	 samples 0, channels 4
120192307    	test_s24_f32d                    sse2 	 samples 0, channels 4
119047619    	test_s24_f32d                    sse41 	 samples 0, channels 4
45269352     	test_s24_f32d                    avx2 	 samples 0, channels 4
383141762    	test_s24_f32d                    c 	 samples 0, channels 6
98039215     	test_s24_f32d                    sse2 	 samples 0, channels 6
97560975     	test_s24_f32d                    sse41 	 samples 0, channels 6
90009000     	test_s24_f32d                    ssse3 	 samples 0, channels 6
34879665     	test_s24_f32d                    avx2 	 samples 0, channels 6
366300366    	test_s24_f32d                    c 	 samples 0, channels 8
130208333    	test_s24_f32d                    ssse3 	 samples 0, channels 8
96805421     	test_s24_f32d                    sse2 	 samples 0, channels 8
78678206     	test_s24_f32d                    sse41 	 samples 0, channels 8
38910505     	test_s24_f32d                    avx2 	 samples 0, channels 8
358422939    	test_s24_f32d                    c 	 samples 0, channels 11
65530799     	test_s24_f32d                    ssse3 	 samples 0, channels 11
63331222     	test_s24_f32d                    sse2 	 samples 0, channels 11
62695924     	test_s24_f32d                    sse41 	 samples 0, channels 11
26910656     	test_s24_f32d                    avx2 	 samples 0, channels 11
229357798    	test_s24_f32d                    sse41 	 samples 1, channels 1
169491525    	test_s24_f32d                    c 	 samples 1, channels 1
134408602    	test_s24_f32d                    ssse3 	 samples 1, channels 1
127226463    	test_s24_f32d                    sse2 	 samples 1, channels 1
58858151     	test_s24_f32d                    avx2 	 samples 1, channels 1
130378096    	test_s24_f32d                    c 	 samples 1, channels 2
120627261    	test_s24_f32d                    sse41 	 samples 1, channels 2
116009280    	test_s24_f32d                    sse2 	 samples 1, channels 2
114678899    	test_s24_f32d                    avx2 	 samples 1, channels 2
93196644     	test_s24_f32d                    ssse3 	 samples 1, channels 2
89928057     	test_s24_f32d                    c 	 samples 1, channels 4
89285714     	test_s24_f32d                    ssse3 	 samples 1, channels 4
81366965     	test_s24_f32d                    sse2 	 samples 1, channels 4
78678206     	test_s24_f32d                    sse41 	 samples 1, channels 4
30506406     	test_s24_f32d                    avx2 	 samples 1, channels 4
95785440     	test_s24_f32d                    c 	 samples 1, channels 6
69252077     	test_s24_f32d                    avx2 	 samples 1, channels 6
62500000     	test_s24_f32d                    sse2 	 samples 1, channels 6
58719906     	test_s24_f32d                    sse41 	 samples 1, channels 6
57736720     	test_s24_f32d                    ssse3 	 samples 1, channels 6
79554494     	test_s24_f32d                    c 	 samples 1, channels 8
62735257     	test_s24_f32d                    ssse3 	 samples 1, channels 8
61576354     	test_s24_f32d                    avx2 	 samples 1, channels 8
56179775     	test_s24_f32d                    sse2 	 samples 1, channels 8
45620437     	test_s24_f32d                    sse41 	 samples 1, channels 8
62578222     	test_s24_f32d                    c 	 samples 1, channels 11
43668122     	test_s24_f32d                    avx2 	 samples 1, channels 11
36616623     	test_s24_f32d                    ssse3 	 samples 1, channels 11
35958288     	test_s24_f32d                    sse2 	 samples 1, channels 11
35211267     	test_s24_f32d                    sse41 	 samples 1, channels 11
16233766     	test_s24_f32d                    sse41 	 samples 12, channels 11
11781338     	test_s24_f32d                    sse2 	 samples 12, channels 11
7321180      	test_s24_f32d                    c 	 samples 12, channels 11
1666222      	test_s24_f32d                    ssse3 	 samples 12, channels 11
1592610      	test_s24_f32d                    avx2 	 samples 12, channels 11
30093289     	test_s24_f32d                    ssse3 	 samples 16, channels 8
17500875     	test_s24_f32d                    sse41 	 samples 16, channels 8
15044380     	test_s24_f32d                    sse2 	 samples 16, channels 8
7410701      	test_s24_f32d                    c 	 samples 16, channels 8
4865706      	test_s24_f32d                    avx2 	 samples 16, channels 8
9276437      	test_s24_f32d                    sse41 	 samples 22, channels 6
8798944      	test_s24_f32d                    ssse3 	 samples 22, channels 6
8566044      	test_s24_f32d                    avx2 	 samples 22, channels 6
7436049      	test_s24_f32d                    sse2 	 samples 22, channels 6
7041757      	test_s24_f32d                    c 	 samples 22, channels 6
32499187     	test_s24_f32d                    ssse3 	 samples 32, channels 4
18814675     	test_s24_f32d                    sse41 	 samples 32, channels 4
17876296     	test_s24_f32d                    sse2 	 samples 32, channels 4
6963788      	test_s24_f32d                    c 	 samples 32, channels 4
4444641      	test_s24_f32d                    avx2 	 samples 32, channels 4
2228412      	test_s24_f32d                    avx2 	 samples 47, channels 11
2145278      	test_s24_f32d                    ssse3 	 samples 47, channels 11
2061005      	test_s24_f32d                    sse2 	 samples 47, channels 11
2017919      	test_s24_f32d                    sse41 	 samples 47, channels 11
1860153      	test_s24_f32d                    c 	 samples 47, channels 11
21358393     	test_s24_f32d                    sse2 	 samples 64, channels 2
20933640     	test_s24_f32d                    ssse3 	 samples 64, channels 2
17708517     	test_s24_f32d                    sse41 	 samples 64, channels 2
5524251      	test_s24_f32d                    c 	 samples 64, channels 2
3818980      	test_s24_f32d                    avx2 	 samples 64, channels 2
2424301      	test_s24_f32d                    avx2 	 samples 65, channels 8
2229604      	test_s24_f32d                    ssse3 	 samples 65, channels 8
2207359      	test_s24_f32d                    sse41 	 samples 65, channels 8
2205752      	test_s24_f32d                    sse2 	 samples 65, channels 8
1823852      	test_s24_f32d                    c 	 samples 65, channels 8
2486263      	test_s24_f32d                    sse41 	 samples 86, channels 6
2354104      	test_s24_f32d                    avx2 	 samples 86, channels 6
2326771      	test_s24_f32d                    ssse3 	 samples 86, channels 6
2157171      	test_s24_f32d                    sse2 	 samples 86, channels 6
1802581      	test_s24_f32d                    c 	 samples 86, channels 6
17470300     	test_s24_f32d                    ssse3 	 samples 128, channels 1
16966406     	test_s24_f32d                    sse2 	 samples 128, channels 1
16178611     	test_s24_f32d                    sse41 	 samples 128, channels 1
4923198      	test_s24_f32d                    c 	 samples 128, channels 1
3178740      	test_s24_f32d                    avx2 	 samples 128, channels 1
2476596      	test_s24_f32d                    avx2 	 samples 129, channels 4
2271591      	test_s24_f32d                    ssse3 	 samples 129, channels 4
2252861      	test_s24_f32d                    sse2 	 samples 129, channels 4
1204572      	test_s24_f32d                    sse41 	 samples 129, channels 4
990746       	test_s24_f32d                    c 	 samples 129, channels 4
2823502      	test_s24_f32d                    ssse3 	 samples 257, channels 2
2271178      	test_s24_f32d                    avx2 	 samples 257, channels 2
2094284      	test_s24_f32d                    sse2 	 samples 257, channels 2
1536664      	test_s24_f32d                    sse41 	 samples 257, channels 2
1422090      	test_s24_f32d                    c 	 samples 257, channels 2
305392       	test_s24_f32d                    avx2 	 samples 373, channels 11
278794       	test_s24_f32d                    sse2 	 samples 373, channels 11
247522       	test_s24_f32d                    sse41 	 samples 373, channels 11
223509       	test_s24_f32d                    ssse3 	 samples 373, channels 11
207511       	test_s24_f32d                    c 	 samples 373, channels 11
1397389      	test_s24_f32d                    ssse3 	 samples 512, channels 8
997735       	test_s24_f32d                    sse2 	 samples 512, channels 8
367878       	test_s24_f32d                    sse41 	 samples 512, channels 8
235071       	test_s24_f32d                    c 	 samples 512, channels 8
100529       	test_s24_f32d                    avx2 	 samples 512, channels 8
6705109      	test_s24_f32d                    sse2 	 samples 513, channels 1
6682258      	test_s24_f32d                    ssse3 	 samples 513, channels 1
3027642      	test_s24_f32d                    sse41 	 samples 513, channels 1
1276878      	test_s24_f32d                    c 	 samples 513, channels 1
774767       	test_s24_f32d                    avx2 	 samples 513, channels 1
314916       	test_s24_f32d                    ssse3 	 samples 683, channels 6
310942       	test_s24_f32d                    avx2 	 samples 683, channels 6
283637       	test_s24_f32d                    sse2 	 samples 683, channels 6
270304       	test_s24_f32d                    sse41 	 samples 683, channels 6
229506       	test_s24_f32d                    c 	 samples 683, channels 6
1426879      	test_s24_f32d                    ssse3 	 samples 1024, channels 4
733729       	test_s24_f32d                    sse2 	 samples 1024, channels 4
440693       	test_s24_f32d                    sse41 	 samples 1024, channels 4
188824       	test_s24_f32d                    c 	 samples 1024, channels 4
121437       	test_s24_f32d                    avx2 	 samples 1024, channels 4
1074887      	test_s24_f32d                    sse2 	 samples 2048, channels 2
834543       	test_s24_f32d                    ssse3 	 samples 2048, channels 2
457080       	test_s24_f32d                    sse41 	 samples 2048, channels 2
165375       	test_s24_f32d                    c 	 samples 2048, channels 2
101452       	test_s24_f32d                    avx2 	 samples 2048, channels 2
1031097      	test_s24_f32d                    sse2 	 samples 4096, channels 1
958938       	test_s24_f32d                    ssse3 	 samples 4096, channels 1
423262       	test_s24_f32d                    sse41 	 samples 4096, channels 1
151526       	test_s24_f32d                    c 	 samples 4096, channels 1
93461        	test_s24_f32d                    avx2 	 samples 4096, channels 1
497512437    	test_s24d_f32                    c 	 samples 0, channels 1
520833333    	test_s24d_f32                    c 	 samples 0, channels 2
591715976    	test_s24d_f32                    c 	 samples 0, channels 4
602409638    	test_s24d_f32                    c 	 samples 0, channels 6
602409638    	test_s24d_f32                    c 	 samples 0, channels 8
598802395    	test_s24d_f32                    c 	 samples 0, channels 11
271739130    	test_s24d_f32                    c 	 samples 1, channels 1
210084033    	test_s24d_f32                    c 	 samples 1, channels 2
145348837    	test_s24d_f32                    c 	 samples 1, channels 4
107066381    	test_s24d_f32                    c 	 samples 1, channels 6
94966761     	test_s24d_f32                    c 	 samples 1, channels 8
76277650     	test_s24d_f32                    c 	 samples 1, channels 11
7219695      	test_s24d_f32                    c 	 samples 12, channels 11
7434391      	test_s24d_f32                    c 	 samples 16, channels 8
7191657      	test_s24d_f32                    c 	 samples 22, channels 6
7268498      	test_s24d_f32                    c 	 samples 32, channels 4
1859358      	test_s24d_f32                    c 	 samples 47, channels 11
6045949      	test_s24d_f32                    c 	 samples 64, channels 2
1840739      	test_s24d_f32                    c 	 samples 65, channels 8
1842808      	test_s24d_f32                    c 	 samples 86, channels 6
5382421      	test_s24d_f32                    c 	 samples 128, channels 1
1617154      	test_s24d_f32                    c 	 samples 129, channels 4
1588335      	test_s24d_f32                    c 	 samples 257, channels 2
237834       	test_s24d_f32                    c 	 samples 373, channels 11
203830       	test_s24d_f32                    c 	 samples 512, channels 8
887366       	test_s24d_f32                    c 	 samples 513, channels 1
175207       	test_s24d_f32                    c 	 samples 683, channels 6
158181       	test_s24d_f32                    c 	 samples 1024, channels 4
139586       	test_s24d_f32                    c 	 samples 2048, channels 2
149275       	test_s24d_f32                    c 	 samples 4096, channels 1
227790432    	test_s24d_f32d                   c 	 samples 0, channels 1
540540540    	test_s24d_f32d                   c 	 samples 0, channels 2
558659217    	test_s24d_f32d                   c 	 samples 0, channels 4
581395348    	test_s24d_f32d                   c 	 samples 0, channels 6
578034682    	test_s24d_f32d                   c 	 samples 0, channels 8
581395348    	test_s24d_f32d                   c 	 samples 0, channels 11
182815356    	test_s24d_f32d                   c 	 samples 1, channels 1
178890876    	test_s24d_f32d                   c 	 samples 1, channels 2
116550116    	test_s24d_f32d                   c 	 samples 1, channels 4
86355785     	test_s24d_f32d                   c 	 samples 1, channels 6
67430883     	test_s24d_f32d                   c 	 samples 1, channels 8
51733057     	test_s24d_f32d                   c 	 samples 1, channels 11
4528780      	test_s24d_f32d                   c 	 samples 12, channels 11
807924       	test_s24d_f32d                   c 	 samples 16, channels 8
8823010      	test_s24d_f32d                   c 	 samples 22, channels 6
7900142      	test_s24d_f32d                   c 	 samples 32, channels 4
2340550      	test_s24d_f32d                   c 	 samples 47, channels 11
10400416     	test_s24d_f32d                   c 	 samples 64, channels 2
3140210      	test_s24d_f32d                   c 	 samples 65, channels 8
1162101      	test_s24d_f32d                   c 	 samples 86, channels 6
11648223     	test_s24d_f32d                   c 	 samples 128, channels 1
3256586      	test_s24d_f32d                   c 	 samples 129, channels 4
3333888      	test_s24d_f32d                   c 	 samples 257, channels 2
274158       	test_s24d_f32d                   c 	 samples 373, channels 11
362594       	test_s24d_f32d                   c 	 samples 512, channels 8
612249       	test_s24d_f32d                   c 	 samples 513, channels 1
166681       	test_s24d_f32d                   c 	 samples 683, channels 6
376674       	test_s24d_f32d                   c 	 samples 1024, channels 4
424086       	test_s24d_f32d                   c 	 samples 2048, channels 2
409617       	test_s24d_f32d                   c 	 samples 4096, channels 1
157232704    	test_s32_f32                     c 	 samples 0, channels 1
534759358    	test_s32_f32                     c 	 samples 0, channels 2
588235294    	test_s32_f32                     c 	 samples 0, channels 4
606060606    	test_s32_f32                     c 	 samples 0, channels 6
609756097    	test_s32_f32                     c 	 samples 0, channels 8
602409638    	test_s32_f32                     c 	 samples 0, channels 11
383141762    	test_s32_f32                     c 	 samples 1, channels 1
284900284    	test_s32_f32                     c 	 samples 1, channels 2
313479623    	test_s32_f32                     c 	 samples 1, channels 4
237529691    	test_s32_f32                     c 	 samples 1, channels 6
268096514    	test_s32_f32                     c 	 samples 1, channels 8
200803212    	test_s32_f32                     c 	 samples 1, channels 11
42771599     	test_s32_f32                     c 	 samples 12, channels 11
44923629     	test_s32_f32                     c 	 samples 16, channels 8
43402777     	test_s32_f32                     c 	 samples 22, channels 6
44943820     	test_s32_f32                     c 	 samples 32, channels 4
16228497     	test_s32_f32                     c 	 samples 47, channels 11
44642857     	test_s32_f32                     c 	 samples 64, channels 2
15959144     	test_s32_f32                     c 	 samples 65, channels 8
16283992     	test_s32_f32                     c 	 samples 86, channels 6
44365572     	test_s32_f32                     c 	 samples 128, channels 1
16241676     	test_s32_f32                     c 	 samples 129, channels 4
13133701     	test_s32_f32                     c 	 samples 257, channels 2
2619995      	test_s32_f32                     c 	 samples 373, channels 11
2615746      	test_s32_f32                     c 	 samples 512, channels 8
13078733     	test_s32_f32                     c 	 samples 513, channels 1
2619515      	test_s32_f32                     c 	 samples 683, channels 6
2614720      	test_s32_f32                     c 	 samples 1024, channels 4
2599630      	test_s32_f32                     c 	 samples 2048, channels 2
1773521      	test_s32_f32                     c 	 samples 4096, channels 1
289855072    	test_s32_f32d                    c 	 samples 0, channels 1
163666121    	test_s32_f32d                    sse2 	 samples 0, channels 1
111982082    	test_s32_f32d                    avx2 	 samples 0, channels 1
523560209    	test_s32_f32d                    c 	 samples 0, channels 2
140252454    	test_s32_f32d                    avx2 	 samples 0, channels 2
84745762     	test_s32_f32d                    sse2 	 samples 0, channels 2
584795321    	test_s32_f32d                    c 	 samples 0, channels 4
109890109    	test_s32_f32d                    avx2 	 samples 0, channels 4
63371356     	test_s32_f32d                    sse2 	 samples 0, channels 4
602409638    	test_s32_f32d                    c 	 samples 0, channels 6
85616438     	test_s32_f32d                    avx2 	 samples 0, channels 6
54854635     	test_s32_f32d                    sse2 	 samples 0, channels 6
606060606    	test_s32_f32d                    c 	 samples 0, channels 8
102354145    	test_s32_f32d                    avx2 	 samples 0, channels 8
41823504     	test_s32_f32d                    sse2 	 samples 0, channels 8
602409638    	test_s32_f32d                    c 	 samples 0, channels 11
73367571     	test_s32_f32d                    avx2 	 samples 0, channels 11
26413100     	test_s32_f32d                    sse2 	 samples 0, channels 11
383141762    	test_s32_f32d                    c 	 samples 1, channels 1
190476190    	test_s32_f32d                    avx2 	 samples 1, channels 1
146412884    	test_s32_f32d                    sse2 	 samples 1, channels 1
289017341    	test_s32_f32d                    c 	 samples 1, channels 2
122399020    	test_s32_f32d                    avx2 	 samples 1, channels 2
70472163     	test_s32_f32d                    sse2 	 samples 1, channels 2
211864406    	test_s32_f32d                    c 	 samples 1, channels 4
97943192     	test_s32_f32d                    avx2 	 samples 1, channels 4
49261083     	test_s32_f32d                    sse2 	 samples 1, channels 4
176991150    	test_s32_f32d                    c 	 samples 1, channels 6
69979006     	test_s32_f32d                    avx2 	 samples 1, channels 6
38153376     	test_s32_f32d                    sse2 	 samples 1, channels 6
143061516    	test_s32_f32d                    c 	 samples 1, channels 8
76745970     	test_s32_f32d                    avx2 	 samples 1, channels 8
30703101     	test_s32_f32d                    sse2 	 samples 1, channels 8
114810562    	test_s32_f32d                    c 	 samples 1, channels 11
51813471     	test_s32_f32d                    avx2 	 samples 1, channels 11
23894862     	test_s32_f32d                    sse2 	 samples 1, channels 11
17943656     	test_s32_f32d                    avx2 	 samples 12, channels 11
12193634     	test_s32_f32d                    c 	 samples 12, channels 11
10637166     	test_s32_f32d                    sse2 	 samples 12, channels 11
12634238     	test_s32_f32d                    sse2 	 samples 16, channels 8
12430080     	test_s32_f32d                    c 	 samples 16, channels 8
7105805      	test_s32_f32d                    avx2 	 samples 16, channels 8
19361084     	test_s32_f32d                    avx2 	 samples 22, channels 6
12281994     	test_s32_f32d                    c 	 samples 22, channels 6
1181544      	test_s32_f32d                    sse2 	 samples 22, channels 6
13927576     	test_s32_f32d                    sse2 	 samples 32, channels 4
12634238     	test_s32_f32d                    c 	 samples 32, channels 4
7177720      	test_s32_f32d                    avx2 	 samples 32, channels 4
5019324      	test_s32_f32d                    avx2 	 samples 47, channels 11
3123828      	test_s32_f32d                    c 	 samples 47, channels 11
2438013      	test_s32_f32d                    sse2 	 samples 47, channels 11
14564520     	test_s32_f32d                    sse2 	 samples 64, channels 2
10534077     	test_s32_f32d                    c 	 samples 64, channels 2
6910850      	test_s32_f32d                    avx2 	 samples 64, channels 2
5777007      	test_s32_f32d                    avx2 	 samples 65, channels 8
3389830      	test_s32_f32d                    c 	 samples 65, channels 8
2698254      	test_s32_f32d                    sse2 	 samples 65, channels 8
5627145      	test_s32_f32d                    avx2 	 samples 86, channels 6
3370180      	test_s32_f32d                    sse2 	 samples 86, channels 6
2968063      	test_s32_f32d                    c 	 samples 86, channels 6
14423770     	test_s32_f32d                    sse2 	 samples 128, channels 1
8046994      	test_s32_f32d                    c 	 samples 128, channels 1
6909894      	test_s32_f32d                    avx2 	 samples 128, channels 1
3526466      	test_s32_f32d                    c 	 samples 129, channels 4
3174300      	test_s32_f32d                    avx2 	 samples 129, channels 4
810865       	test_s32_f32d                    sse2 	 samples 129, channels 4
5885468      	test_s32_f32d                    avx2 	 samples 257, channels 2
3641925      	test_s32_f32d                    sse2 	 samples 257, channels 2
2802926      	test_s32_f32d                    c 	 samples 257, channels 2
743522       	test_s32_f32d                    avx2 	 samples 373, channels 11
526909       	test_s32_f32d                    sse2 	 samples 373, channels 11
384852       	test_s32_f32d                    c 	 samples 373, channels 11
971401       	test_s32_f32d                    sse2 	 samples 512, channels 8
306288       	test_s32_f32d                    c 	 samples 512, channels 8
202680       	test_s32_f32d                    avx2 	 samples 512, channels 8
2120261      	test_s32_f32d                    c 	 samples 513, channels 1
1561377      	test_s32_f32d                    sse2 	 samples 513, channels 1
1148567      	test_s32_f32d                    avx2 	 samples 513, channels 1
796032       	test_s32_f32d                    avx2 	 samples 683, channels 6
454083       	test_s32_f32d                    c 	 samples 683, channels 6
451932       	test_s32_f32d                    sse2 	 samples 683, channels 6
435820       	test_s32_f32d                    c 	 samples 1024, channels 4
414171       	test_s32_f32d                    sse2 	 samples 1024, channels 4
228430       	test_s32_f32d                    avx2 	 samples 1024, channels 4
610578       	test_s32_f32d                    sse2 	 samples 2048, channels 2
227659       	test_s32_f32d                    c 	 samples 2048, channels 2
181848       	test_s32_f32d                    avx2 	 samples 2048, channels 2
387963       	test_s32_f32d                    sse2 	 samples 4096, channels 1
256585       	test_s32_f32d                    c 	 samples 4096, channels 1
181541       	test_s32_f32d                    avx2 	 samples 4096, channels 1
490196078    	test_s32d_f32                    c 	 samples 0, channels 1
529100529    	test_s32d_f32                    c 	 samples 0, channels 2
588235294    	test_s32d_f32                    c 	 samples 0, channels 4
606060606    	test_s32d_f32                    c 	 samples 0, channels 6
606060606    	test_s32d_f32                    c 	 samples 0, channels 8
598802395    	test_s32d_f32                    c 	 samples 0, channels 11
383141762    	test_s32d_f32                    c 	 samples 1, channels 1
298507462    	test_s32d_f32                    c 	 samples 1, channels 2
214592274    	test_s32d_f32                    c 	 samples 1, channels 4
160000000    	test_s32d_f32                    c 	 samples 1, channels 6
145985401    	test_s32d_f32                    c 	 samples 1, channels 8
131061598    	test_s32d_f32                    c 	 samples 1, channels 11
14869888     	test_s32d_f32                    c 	 samples 12, channels 11
13138877     	test_s32d_f32                    c 	 samples 16, channels 8
12192148     	test_s32d_f32                    c 	 samples 22, channels 6
12517211     	test_s32d_f32                    c 	 samples 32, channels 4
3080524      	test_s32d_f32                    c 	 samples 47, channels 11
10974539     	test_s32d_f32                    c 	 samples 64, channels 2
3629500      	test_s32d_f32                    c 	 samples 65, channels 8
3628710      	test_s32d_f32                    c 	 samples 86, channels 6
8008328      	test_s32d_f32                    c 	 samples 128, channels 1
3484077      	test_s32d_f32                    c 	 samples 129, channels 4
1105179      	test_s32d_f32                    c 	 samples 257, channels 2
351186       	test_s32d_f32                    c 	 samples 373, channels 11
264667       	test_s32d_f32                    c 	 samples 512, channels 8
2108814      	test_s32d_f32                    c 	 samples 513, channels 1
475952       	test_s32d_f32                    c 	 samples 683, channels 6
395452       	test_s32d_f32                    c 	 samples 1024, channels 4
369114       	test_s32d_f32                    c 	 samples 2048, channels 2
267088       	test_s32d_f32                    c 	 samples 4096, channels 1
465116279    	test_s32d_f32d                   c 	 samples 0, channels 1
571428571    	test_s32d_f32d                   c 	 samples 0, channels 2
568181818    	test_s32d_f32d                   c 	 samples 0, channels 4
595238095    	test_s32d_f32d                   c 	 samples 0, channels 6
606060606    	test_s32d_f32d                   c 	 samples 0, channels 8
602409638    	test_s32d_f32d                   c 	 samples 0, channels 11
249376558    	test_s32d_f32d                   c 	 samples 1, channels 1
207468879    	test_s32d_f32d                   c 	 samples 1, channels 2
125470514    	test_s32d_f32d                   c 	 samples 1, channels 4
103199174    	test_s32d_f32d                   c 	 samples 1, channels 6
81967213     	test_s32d_f32d                   c 	 samples 1, channels 8
63694267     	test_s32d_f32d                   c 	 samples 1, channels 11
27746947     	test_s32d_f32d                   c 	 samples 12, channels 11
30021014     	test_s32d_f32d                   c 	 samples 16, channels 8
29248318     	test_s32d_f32d                   c 	 samples 22, channels 6
41580041     	test_s32d_f32d                   c 	 samples 32, channels 4
14845605     	test_s32d_f32d                   c 	 samples 47, channels 11
58651026     	test_s32d_f32d                   c 	 samples 64, channels 2
16575501     	test_s32d_f32d                   c 	 samples 65, channels 8
16747613     	test_s32d_f32d                   c 	 samples 86, channels 6
42034468     	test_s32d_f32d                   c 	 samples 128, channels 1
11345586     	test_s32d_f32d                   c 	 samples 129, channels 4
13933398     	test_s32d_f32d                   c 	 samples 257, channels 2
1896381      	test_s32d_f32d                   c 	 samples 373, channels 11
2071980      	test_s32d_f32d                   c 	 samples 512, channels 8
15979546     	test_s32d_f32d                   c 	 samples 513, channels 1
2152111      	test_s32d_f32d                   c 	 samples 683, channels 6
2228163      	test_s32d_f32d                   c 	 samples 1024, channels 4
2325148      	test_s32d_f32d                   c 	 samples 2048, channels 2
2369724      	test_s32d_f32d                   c 	 samples 4096, channels 1
109409190    	test_u8_f32                      c 	 samples 0, channels 1
598802395    	test_u8_f32                      c 	 samples 0, channels 2
546448087    	test_u8_f32                      c 	 samples 0, channels 4
606060606    	test_u8_f32                      c 	 samples 0, channels 6
606060606    	test_u8_f32                      c 	 samples 0, channels 8
609756097    	test_u8_f32                      c 	 samples 0, channels 11
317460317    	test_u8_f32                      c 	 samples 1, channels 1
248138957    	test_u8_f32                      c 	 samples 1, channels 2
178571428    	test_u8_f32                      c 	 samples 1, channels 4
145348837    	test_u8_f32                      c 	 samples 1, channels 6
161290322    	test_u8_f32                      c 	 samples 1, channels 8
123915737    	test_u8_f32                      c 	 samples 1, channels 11
42052144     	test_u8_f32                      c 	 samples 12, channels 11
46296296     	test_u8_f32                      c 	 samples 16, channels 8
41118421     	test_u8_f32                      c 	 samples 22, channels 6
46061722     	test_u8_f32                      c 	 samples 32, channels 4
11946004     	test_u8_f32                      c 	 samples 47, channels 11
46425255     	test_u8_f32                      c 	 samples 64, channels 2
12083131     	test_u8_f32                      c 	 samples 65, channels 8
12115338     	test_u8_f32                      c 	 samples 86, channels 6
45167118     	test_u8_f32                      c 	 samples 128, channels 1
12012012     	test_u8_f32                      c 	 samples 129, channels 4
12212994     	test_u8_f32                      c 	 samples 257, channels 2
1425598      	test_u8_f32                      c 	 samples 373, channels 11
868130       	test_u8_f32                      c 	 samples 512, channels 8
12171372     	test_u8_f32                      c 	 samples 513, channels 1
769585       	test_u8_f32                      c 	 samples 683, channels 6
1724019      	test_u8_f32                      c 	 samples 1024, channels 4
1724940      	test_u8_f32                      c 	 samples 2048, channels 2
1713619      	test_u8_f32                      c 	 samples 4096, channels 1
492610837    	test_u8_f32d                     c 	 samples 0, channels 1
520833333    	test_u8_f32d                     c 	 samples 0, channels 2
598802395    	test_u8_f32d                     c 	 samples 0, channels 4
602409638    	test_u8_f32d                     c 	 samples 0, channels 6
602409638    	test_u8_f32d                     c 	 samples 0, channels 8
613496932    	test_u8_f32d                     c 	 samples 0, channels 11
316455696    	test_u8_f32d                     c 	 samples 1, channels 1
270270270    	test_u8_f32d                     c 	 samples 1, channels 2
192678227    	test_u8_f32d                     c 	 samples 1, channels 4
147275405    	test_u8_f32d                     c 	 samples 1, channels 6
122699386    	test_u8_f32d                     c 	 samples 1, channels 8
96993210     	test_u8_f32d                     c 	 samples 1, channels 11
724128       	test_u8_f32d                     c 	 samples 12, channels 11
11706860     	test_u8_f32d                     c 	 samples 16, channels 8
9897070      	test_u8_f32d                     c 	 samples 22, channels 6
9259259      	test_u8_f32d                     c 	 samples 32, channels 4
2959981      	test_u8_f32d                     c 	 samples 47, channels 11
8719155      	test_u8_f32d                     c 	 samples 64, channels 2
2884338      	test_u8_f32d                     c 	 samples 65, channels 8
2847137      	test_u8_f32d                     c 	 samples 86, channels 6
6815703      	test_u8_f32d                     c 	 samples 128, channels 1
2500312      	test_u8_f32d                     c 	 samples 129, channels 4
2295367      	test_u8_f32d                     c 	 samples 257, channels 2
289483       	test_u8_f32d                     c 	 samples 373, channels 11
161902       	test_u8_f32d                     c 	 samples 512, channels 8
1505343      	test_u8_f32d                     c 	 samples 513, channels 1
220426       	test_u8_f32d                     c 	 samples 683, channels 6
225803       	test_u8_f32d                     c 	 samples 1024, channels 4
242015       	test_u8_f32d                     c 	 samples 2048, channels 2
225657       	test_u8_f32d                     c 	 samples 4096, channels 1
487804878    	test_u8d_f32                     c 	 samples 0, channels 1
507614213    	test_u8d_f32                     c 	 samples 0, channels 2
602409638    	test_u8d_f32                     c 	 samples 0, channels 4
609756097    	test_u8d_f32                     c 	 samples 0, channels 6
561797752    	test_u8d_f32                     c 	 samples 0, channels 8
568181818    	test_u8d_f32                     c 	 samples 0, channels 11
336700336    	test_u8d_f32                     c 	 samples 1, channels 1
257069408    	test_u8d_f32                     c 	 samples 1, channels 2
178571428    	test_u8d_f32                     c 	 samples 1, channels 4
144092219    	test_u8d_f32                     c 	 samples 1, channels 6
122399020    	test_u8d_f32                     c 	 samples 1, channels 8
91407678     	test_u8d_f32                     c 	 samples 1, channels 11
11479738     	test_u8d_f32                     c 	 samples 12, channels 11
8901548      	test_u8d_f32                     c 	 samples 16, channels 8
10939722     	test_u8d_f32                     c 	 samples 22, channels 6
9401146      	test_u8d_f32                     c 	 samples 32, channels 4
2912479      	test_u8d_f32                     c 	 samples 47, channels 11
8649022      	test_u8d_f32                     c 	 samples 64, channels 2
2848191      	test_u8d_f32                     c 	 samples 65, channels 8
2741303      	test_u8d_f32                     c 	 samples 86, channels 6
1855631      	test_u8d_f32                     c 	 samples 128, channels 1
2510166      	test_u8d_f32                     c 	 samples 129, channels 4
2285662      	test_u8d_f32                     c 	 samples 257, channels 2
360024       	test_u8d_f32                     c 	 samples 373, channels 11
371131       	test_u8d_f32                     c 	 samples 512, channels 8
1647473      	test_u8d_f32                     c 	 samples 513, channels 1
196673       	test_u8d_f32                     c 	 samples 683, channels 6
323222       	test_u8d_f32                     c 	 samples 1024, channels 4
287018       	test_u8d_f32                     c 	 samples 2048, channels 2
191156       	test_u8d_f32                     c 	 samples 4096, channels 1
304878048    	test_u8d_f32d                    c 	 samples 0, channels 1
520833333    	test_u8d_f32d                    c 	 samples 0, channels 2
584795321    	test_u8d_f32d                    c 	 samples 0, channels 4
578034682    	test_u8d_f32d                    c 	 samples 0, channels 6
581395348    	test_u8d_f32d                    c 	 samples 0, channels 8
581395348    	test_u8d_f32d                    c 	 samples 0, channels 11
183823529    	test_u8d_f32d                    c 	 samples 1, channels 1
190476190    	test_u8d_f32d                    c 	 samples 1, channels 2
131578947    	test_u8d_f32d                    c 	 samples 1, channels 4
101936799    	test_u8d_f32d                    c 	 samples 1, channels 6
82034454     	test_u8d_f32d                    c 	 samples 1, channels 8
62073246     	test_u8d_f32d                    c 	 samples 1, channels 11
14200511     	test_u8d_f32d                    c 	 samples 12, channels 11
33134526     	test_u8d_f32d                    c 	 samples 16, channels 8
20234722     	test_u8d_f32d                    c 	 samples 22, channels 6
38240917     	test_u8d_f32d                    c 	 samples 32, channels 4
7014098      	test_u8d_f32d                    c 	 samples 47, channels 11
41736227     	test_u8d_f32d                    c 	 samples 64, channels 2
10436234     	test_u8d_f32d                    c 	 samples 65, channels 8
9241290      	test_u8d_f32d                    c 	 samples 86, channels 6
41806020     	test_u8d_f32d                    c 	 samples 128, channels 1
11272686     	test_u8d_f32d                    c 	 samples 129, channels 4
12195121     	test_u8d_f32d                    c 	 samples 257, channels 2
1341777      	test_u8d_f32d                    c 	 samples 373, channels 11
1591089      	test_u8d_f32d                    c 	 samples 512, channels 8
12162490     	test_u8d_f32d                    c 	 samples 513, channels 1
934527       	test_u8d_f32d                    c 	 samples 683, channels 6
1649593      	test_u8d_f32d                    c 	 samples 1024, channels 4
1676024      	test_u8d_f32d                    c 	 samples 2048, channels 2
1692476      	test_u8d_f32d                    c 	 samples 4096, channels 1
got get CPU flags 1035225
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
93545369     	native           avx 	22050->48000 samples 0, channels 2
89325591     	native           ssse3 	22050->48000 samples 0, channels 2
85653104     	native           sse 	22050->48000 samples 0, channels 2
1751405      	native           c 	22050->48000 samples 0, channels 2
20828993     	native           avx 	22050->48000 samples 1, channels 2
15449980     	native           sse 	22050->48000 samples 1, channels 2
13481631     	native           ssse3 	22050->48000 samples 1, channels 2
4001920      	native           c 	22050->48000 samples 1, channels 2
249236       	native           avx 	22050->48000 samples 128, channels 2
188872       	native           sse 	22050->48000 samples 128, channels 2
130956       	native           ssse3 	22050->48000 samples 128, channels 2
68356        	native           c 	22050->48000 samples 128, channels 2
66743        	native           avx 	22050->48000 samples 513, channels 2
45588        	native           sse 	22050->48000 samples 513, channels 2
30152        	native           ssse3 	22050->48000 samples 513, channels 2
19876        	native           c 	22050->48000 samples 513, channels 2
15825        	native           avx 	22050->48000 samples 4096, channels 2
11323        	native           sse 	22050->48000 samples 4096, channels 2
9172         	native           ssse3 	22050->48000 samples 4096, channels 2
4977         	native           c 	22050->48000 samples 4096, channels 2
90009000     	native           sse 	44100->44100 samples 0, channels 2
89086859     	native           avx 	44100->44100 samples 0, channels 2
87565674     	native           ssse3 	44100->44100 samples 0, channels 2
52452137     	native           c 	44100->44100 samples 0, channels 2
37700282     	native           sse 	44100->44100 samples 1, channels 2
37601052     	native           avx 	44100->44100 samples 1, channels 2
37195462     	native           ssse3 	44100->44100 samples 1, channels 2
8009290      	native           c 	44100->44100 samples 1, channels 2
18365472     	native           sse 	44100->44100 samples 128, channels 2
18281535     	native           ssse3 	44100->44100 samples 128, channels 2
18198362     	native           avx 	44100->44100 samples 128, channels 2
13871549     	native           c 	44100->44100 samples 128, channels 2
11477761     	native           ssse3 	44100->44100 samples 513, channels 2
11393414     	native           sse 	44100->44100 samples 513, channels 2
11262529     	native           avx 	44100->44100 samples 513, channels 2
5610412      	native           c 	44100->44100 samples 513, channels 2
1831736      	native           avx 	44100->44100 samples 4096, channels 2
1824334      	native           sse 	44100->44100 samples 4096, channels 2
1603810      	native           ssse3 	44100->44100 samples 4096, channels 2
1030343      	native           c 	44100->44100 samples 4096, channels 2
99850224     	native           sse 	44100->48000 samples 0, channels 2
95831336     	native           ssse3 	44100->48000 samples 0, channels 2
94029149     	native           c 	44100->48000 samples 0, channels 2
86880973     	native           avx 	44100->48000 samples 0, channels 2
27620494     	native           avx 	44100->48000 samples 1, channels 2
27210884     	native           sse 	44100->48000 samples 1, channels 2
22975301     	native           ssse3 	44100->48000 samples 1, channels 2
7440476      	native           c 	44100->48000 samples 1, channels 2
401347       	native           avx 	44100->48000 samples 128, channels 2
336801       	native           sse 	44100->48000 samples 128, channels 2
292564       	native           ssse3 	44100->48000 samples 128, channels 2
120737       	native           c 	44100->48000 samples 128, channels 2
127747       	native           avx 	44100->48000 samples 513, channels 2
97141        	native           sse 	44100->48000 samples 513, channels 2
73784        	native           ssse3 	44100->48000 samples 513, channels 2
27671        	native           c 	44100->48000 samples 513, channels 2
17415        	native           avx 	44100->48000 samples 4096, channels 2
12134        	native           sse 	44100->48000 samples 4096, channels 2
9642         	native           ssse3 	44100->48000 samples 4096, channels 2
4436         	native           c 	44100->48000 samples 4096, channels 2
95693779     	native           avx 	48000->44100 samples 0, channels 2
88261253     	native           c 	48000->44100 samples 0, channels 2
87374399     	native           ssse3 	48000->44100 samples 0, channels 2
86805555     	native           sse 	48000->44100 samples 0, channels 2
27917364     	native           avx 	48000->44100 samples 1, channels 2
16944844     	native           c 	48000->44100 samples 1, channels 2
14512734     	native           sse 	48000->44100 samples 1, channels 2
11689070     	native           ssse3 	48000->44100 samples 1, channels 2
658926       	native           avx 	48000->44100 samples 128, channels 2
417894       	native           sse 	48000->44100 samples 128, channels 2
312965       	native           ssse3 	48000->44100 samples 128, channels 2
152957       	native           c 	48000->44100 samples 128, channels 2
120879       	native           avx 	48000->44100 samples 513, channels 2
85572        	native           sse 	48000->44100 samples 513, channels 2
82397        	native           ssse3 	48000->44100 samples 513, channels 2
41521        	native           c 	48000->44100 samples 513, channels 2
19407        	native           avx 	48000->44100 samples 4096, channels 2
10496        	native           sse 	48000->44100 samples 4096, channels 2
9131         	native           ssse3 	48000->44100 samples 4096, channels 2
4762         	native           c 	48000->44100 samples 4096, channels 2
91074681     	native           c 	96000->44100 samples 0, channels 2
89887640     	native           avx 	96000->44100 samples 0, channels 2
89126559     	native           sse 	96000->44100 samples 0, channels 2
86956521     	native           ssse3 	96000->44100 samples 0, channels 2
43468811     	native           avx 	96000->44100 samples 1, channels 2
22575911     	native           ssse3 	96000->44100 samples 1, channels 2
22040996     	native           sse 	96000->44100 samples 1, channels 2
16768676     	native           c 	96000->44100 samples 1, channels 2
749844       	native           avx 	96000->44100 samples 128, channels 2
496131       	native           sse 	96000->44100 samples 128, channels 2
167516       	native           c 	96000->44100 samples 128, channels 2
160701       	native           ssse3 	96000->44100 samples 128, channels 2
174289       	native           avx 	96000->44100 samples 513, channels 2
119042       	native           sse 	96000->44100 samples 513, channels 2
56790        	native           ssse3 	96000->44100 samples 513, channels 2
38181        	native           c 	96000->44100 samples 513, channels 2
22092        	native           avx 	96000->44100 samples 4096, channels 2
12120        	native           sse 	96000->44100 samples 4096, channels 2
8847         	native           ssse3 	96000->44100 samples 4096, channels 2
4675         	native           c 	96000->44100 samples 4096, channels 2
96525096     	native           ssse3 	96000->48000 samples 0, channels 2
94117647     	native           c 	96000->48000 samples 0, channels 2
91365920     	native           sse 	96000->48000 samples 0, channels 2
89686098     	native           avx 	96000->48000 samples 0, channels 2
45495905     	native           avx 	96000->48000 samples 1, channels 2
37404151     	native           sse 	96000->48000 samples 1, channels 2
32056419     	native           ssse3 	96000->48000 samples 1, channels 2
19758940     	native           c 	96000->48000 samples 1, channels 2
881387       	native           avx 	96000->48000 samples 128, channels 2
562135       	native           sse 	96000->48000 samples 128, channels 2
346307       	native           ssse3 	96000->48000 samples 128, channels 2
170497       	native           c 	96000->48000 samples 128, channels 2
209624       	native           avx 	96000->48000 samples 513, channels 2
136931       	native           sse 	96000->48000 samples 513, channels 2
91748        	native           ssse3 	96000->48000 samples 513, channels 2
41918        	native           c 	96000->48000 samples 513, channels 2
24636        	native           avx 	96000->48000 samples 4096, channels 2
17333        	native           sse 	96000->48000 samples 4096, channels 2
10912        	native           ssse3 	96000->48000 samples 4096, channels 2
5068         	native           c 	96000->48000 samples 4096, channels 2
got get CPU flags 1035225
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
[D] spa.test-source [test-source.c:844 impl_init()] 0x55d7bd223010: init
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x55d7bd223010: add listener 0x7ffc47851960
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7f9c93f57010: port config direction:0 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f9c93f57010: add port 0:0 position:UNK 0 0 0
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7f9c93f57010: port config direction:1 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f9c93f57010: add port 1:0 position:UNK 0 0 0
[I] spa.audioadapter [audioadapter.c:2192 impl_init()] 0x55d7bd223a60: loaded converter audio.convert, hnd 0x7f9c93f57010, convert 0x7f9c93f57028
[D] spa.audioadapter [audioadapter.c:639 configure_convert()] 0x55d7bd223a60: configure convert 0x7f9c93f57028
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7f9c93f57010: port config direction:1 monitor:0 control:0 mode:0 1
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x55d7bd223010: add listener 0x55d7bd223ac8
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x55d7bd223a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x55d7bd223a60: follower info Output
[D] spa.audioadapter [audioadapter.c:1378 follower_info()] param 1 changed
[D] spa.audioadapter [audioadapter.c:1378 follower_info()] param 2 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 1 flags:00000003
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000007
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x55d7bd223a60: follower port info Output 0x55d7bd2231c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:1455 follower_port_info()] new EnumFormat from follower
[D] spa.audioadapter [audioadapter.c:1461 follower_port_info()] param 3 changed
[D] spa.audioadapter [audioadapter.c:1461 follower_port_info()] param 4 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 0 flags:00000003
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 3 flags:00000005
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x7f9c93f57010: add listener 0x55d7bd223f58
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x55d7bd223a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 10 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 11 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 1 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 2 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 1 flags:00000002
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000006
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 4 flags:00000003
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 5 flags:00000007
[D] spa.audioadapter [audioadapter.c:1205 follower_convert_port_info()] 0x55d7bd223a60: convert port info Output 0x55d7bd2241e8 0000000d
[I] spa.audioadapter [audioadapter.c:1253 follower_convert_port_info()] new EnumFormat from converter
[D] spa.audioadapter [audioadapter.c:1257 follower_convert_port_info()] param 3 changed
[D] spa.audioadapter [audioadapter.c:663 recalc_latency()] 0x55d7bd223a60: 0:0
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x7f9c93f57010: add listener 0x7ffc478512b0
[D] spa.audioconvert [audioconvert.c:2857 impl_node_port_enum_params()] 0x7f9c93f57010: enum params port 0.0 0 15
[D] spa.test-source [test-source.c:604 impl_node_port_set_param()] 0x55d7bd223010: set param 15
[D] spa.audioadapter [audioadapter.c:1242 follower_convert_port_info()] latency: -2 (No such file or directory)
[D] spa.audioadapter [audioadapter.c:1257 follower_convert_port_info()] param 15 changed
[D] spa.audioadapter [audioadapter.c:700 recalc_tag()] 0x55d7bd223a60: 0:0
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x7f9c93f57010: add listener 0x7ffc47850e70
[D] spa.audioconvert [audioconvert.c:2857 impl_node_port_enum_params()] 0x7f9c93f57010: enum params port 0.0 0 17
[D] spa.test-source [test-source.c:604 impl_node_port_set_param()] 0x55d7bd223010: set param 17
[D] spa.audioadapter [audioadapter.c:1249 follower_convert_port_info()] tag: -2 (No such file or directory)
[D] spa.audioadapter [audioadapter.c:1257 follower_convert_port_info()] param 17 changed
[D] spa.audioadapter [audioadapter.c:735 reconfigure_mode()] 0x55d7bd223a60: passthrough mode 0
[D] spa.audioadapter [audioadapter.c:578 configure_format()] 0x55d7bd223a60: configure format:
[D] spa.audioadapter [audioadapter.c:639 configure_convert()] 0x55d7bd223a60: configure convert 0x7f9c93f57028
[D] spa.audioadapter [audioadapter.c:282 link_io()] 0x55d7bd223a60: controls
[D] spa.audioadapter [audioadapter.c:299 link_io()] 0x55d7bd223a60: set RateMatch on follower disabled -2 No such file or directory
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000005
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000007
[D] spa.audioadapter [audioadapter.c:782 reconfigure_mode()] 0x55d7bd223a60: passthrough mode 0
[D] spa.audioadapter [audioadapter.c:282 link_io()] 0x55d7bd223a60: controls
[D] spa.audioadapter [audioadapter.c:299 link_io()] 0x55d7bd223a60: set RateMatch on follower disabled -2 No such file or directory
[T] spa.audioadapter [audioadapter.c:1592 impl_node_add_listener()] 0x55d7bd223a60: add listener 0x7ffc47851a10
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x55d7bd223010: add listener 0x7ffc47851970
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x55d7bd223a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x55d7bd223a60: follower info Output
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
input 0, output 129
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x55d7bd223a60: follower port info Output 0x55d7bd2231c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
input 0, output 129
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x7f9c93f57010: add listener 0x7ffc47851970
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x55d7bd223a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
input 0, output 129
[D] spa.audioadapter [audioadapter.c:1205 follower_convert_port_info()] 0x55d7bd223a60: convert port info Output 0x55d7bd2241e8 0000000d
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:1 change:00000000
input 0, output 129
[D][test-audioadapter.c:190 test_split_setup()] set profile 6@48000
[D] spa.audioadapter [audioadapter.c:794 impl_node_set_param()] 0x55d7bd223a60: set param 11
[D] spa.audioadapter [audioadapter.c:735 reconfigure_mode()] 0x55d7bd223a60: passthrough mode 0
[D] spa.audioadapter [audioadapter.c:578 configure_format()] 0x55d7bd223a60: configure format:
[D] spa.audioadapter [audioadapter.c:639 configure_convert()] 0x55d7bd223a60: configure convert 0x7f9c93f57028
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7f9c93f57010: port config direction:1 monitor:0 control:0 mode:3 0
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x55d7bd223a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 11 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 2 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000006
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 5 flags:00000006
[D] spa.audioadapter [audioadapter.c:282 link_io()] 0x55d7bd223a60: controls
[D] spa.audioadapter [audioadapter.c:299 link_io()] 0x55d7bd223a60: set RateMatch on follower disabled -2 No such file or directory
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000005
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000007
[D] spa.audioadapter [audioadapter.c:782 reconfigure_mode()] 0x55d7bd223a60: passthrough mode 0
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7f9c93f57010: port config direction:1 monitor:0 control:0 mode:3 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f9c93f57010: add port 1:0 position:FL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f9c93f57010: add port 1:1 position:FR 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f9c93f57010: add port 1:2 position:FC 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f9c93f57010: add port 1:3 position:LFE 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f9c93f57010: add port 1:4 position:SL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f9c93f57010: add port 1:5 position:SR 1 0 0
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:0
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:1
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:2
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:3
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:4
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:5
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x55d7bd223a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 11 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 2 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000006
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 5 flags:00000007
[D] spa.audioadapter [audioadapter.c:663 recalc_latency()] 0x55d7bd223a60: 1:0
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x55d7bd223010: add listener 0x7ffc47850930
[D] spa.audioconvert [audioconvert.c:3137 impl_node_port_set_param()] 0x7f9c93f57010: set param port 0.0 15
[D] spa.audioconvert [audioconvert.c:2947 port_set_latency()] 0x7f9c93f57010: set latency direction:0 id:0 (nil)
[D] spa.audioconvert [audioconvert.c:2963 port_set_latency()] 0x7f9c93f57010: set output latency 0.000000-0.000000 0-0 0-0
[D] spa.audioconvert [audioconvert.c:1083 recalc_latencies()] 0x7f9c93f57010: combined output latency 0.000000-0.000000 0-0 0-0
[T] spa.audioadapter [audioadapter.c:1592 impl_node_add_listener()] 0x55d7bd223a60: add listener 0x7ffc47851350
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x55d7bd223010: add listener 0x7ffc47851260
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x55d7bd223a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x55d7bd223a60: follower info Output
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x55d7bd223a60: follower port info Output 0x55d7bd2231c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x7f9c93f57010: add listener 0x7ffc47851260
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x55d7bd223a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:1205 follower_convert_port_info()] 0x55d7bd223a60: convert port info Output 0x55d7bd2241e8 0000000d
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:0
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:1
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:2
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:3
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:4
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:5
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:1 change:00000000
[D][test-audioadapter.c:216 test_split_setup()] set format 2@44100
[D] spa.audioadapter [audioadapter.c:794 impl_node_set_param()] 0x55d7bd223a60: set param 4
[D][test-audioadapter.c:218 test_split_setup()] result 0
[D][test-audioadapter.c:248 test_passthrough_setup()] set profile 2@44100
[D] spa.audioadapter [audioadapter.c:794 impl_node_set_param()] 0x55d7bd223a60: set param 11
[D] spa.audioadapter [audioadapter.c:735 reconfigure_mode()] 0x55d7bd223a60: passthrough mode 1
[D] spa.audioadapter [audioadapter.c:639 configure_convert()] 0x55d7bd223a60: configure convert 0x7f9c93f57028
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7f9c93f57010: port config direction:1 monitor:0 control:0 mode:0 6
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:0
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:1
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:2
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:3
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:4
[D] spa.audioadapter [audioadapter.c:1286 convert_port_info()] 0x55d7bd223a60: port info 1:5
[D] spa.audioadapter [audioadapter.c:1151 convert_node_info()] 0x55d7bd223a60: info change:00000005
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 11 changed
[D] spa.audioadapter [audioadapter.c:1188 convert_node_info()] param 2 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000007
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 5 flags:00000006
[D] spa.audioadapter [audioadapter.c:578 configure_format()] 0x55d7bd223a60: configure format:
[D] spa.audioadapter [audioadapter.c:586 configure_format()]  audio/raw
[D] spa.audioadapter [audioadapter.c:586 configure_format()]            format : (Id) S16LE
[D] spa.audioadapter [audioadapter.c:586 configure_format()]              rate : (Int) 44100
[D] spa.audioadapter [audioadapter.c:586 configure_format()]          channels : (Int) 2
[D] spa.audioadapter [audioadapter.c:586 configure_format()]          position : (Array) < FL, FR >
[D] spa.test-source [test-source.c:604 impl_node_port_set_param()] 0x55d7bd223010: set param 4
[D] spa.test-source [test-source.c:576 port_set_format()] 0x55d7bd223010: set format on port 0 4
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x55d7bd223a60: follower port info Output 0x55d7bd2231c8 00000008 recalc:0
[D] spa.audioadapter [audioadapter.c:1461 follower_port_info()] param 4 changed
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 3 flags:00000006
[D] spa.audioadapter [audioadapter.c:443 negotiate_buffers()] 0x55d7bd223a60: n_buffers:0
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x55d7bd223010: add listener 0x7ffc47850d30
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x55d7bd223a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x55d7bd223a60: follower info Output
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000000
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x55d7bd223a60: follower port info Output 0x55d7bd2231c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000000
[D] spa.audioadapter [audioadapter.c:282 link_io()] 0x55d7bd223a60: controls
[D] spa.audioadapter [audioadapter.c:299 link_io()] 0x55d7bd223a60: set RateMatch on follower disabled -2 No such file or directory
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000005
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000006
[D] spa.audioadapter [audioadapter.c:782 reconfigure_mode()] 0x55d7bd223a60: passthrough mode 1
[T] spa.audioadapter [audioadapter.c:1592 impl_node_add_listener()] 0x55d7bd223a60: add listener 0x7ffc47851350
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x55d7bd223010: add listener 0x7ffc47851260
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x55d7bd223a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x55d7bd223a60: follower info Output
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x55d7bd223a60: follower port info Output 0x55d7bd2231c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55d7bd223a60: info full:1 change:00000000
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

[Full output (.gz)](output/x86_64-on-4.log.gz)

```text
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7fe337389010: port config direction:0 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 0:0 position:UNK 0 0 0
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7fe337389010: port config direction:1 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:0 position:UNK 0 0 0
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x7fe337389010: add listener 0x7ffc401f7ca0
input 129, output 129
port 0 0 0x55fb99fe1028
port 1 0 0x55fb99fe9818
[D] spa.audioconvert [audioconvert.c:3137 impl_node_port_set_param()] 0x7fe337389010: set param port 0.0 4
[D] spa.audioconvert [audioconvert.c:3036 port_set_format()] 0x7fe337389010: 0:0 set format
[D] spa.audioconvert [audioconvert.c:3111 port_set_format()] 0x7fe337389010: 0 4 1
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x7fe337389010: add listener 0x7ffc401f7ca0
port 0 0 0x55fb99fe1028
port 1 0 0x55fb99fe9818
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7fe337389010: port config direction:1 monitor:0 control:0 mode:3 1
port 1 0 (nil)
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:0 position:FL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:1 position:FR 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:2 position:FC 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:3 position:LFE 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:4 position:SL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:5 position:SR 1 0 0
port 1 0 0x55fb99fe9818
port 1 1 0x55fb99ff2008
port 1 2 0x55fb99ffa7f8
port 1 3 0x55fb9a002fe8
port 1 4 0x55fb9a00b7d8
port 1 5 0x55fb9a013fc8
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x7fe337389010: add listener 0x7ffc401f7ca0
port 0 0 0x55fb99fe1028
port 1 0 0x55fb99fe9818
port 1 1 0x55fb99ff2008
port 1 2 0x55fb99ffa7f8
port 1 3 0x55fb9a002fe8
port 1 4 0x55fb9a00b7d8
port 1 5 0x55fb9a013fc8
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7fe337389010: port config direction:1 monitor:0 control:0 mode:3 6
port 1 0 (nil)
port 1 1 (nil)
port 1 2 (nil)
port 1 3 (nil)
port 1 4 (nil)
port 1 5 (nil)
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:0 position:FL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:1 position:FR 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:2 position:RL 1 0 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7fe337389010: add port 1:3 position:RR 1 0 0
port 1 0 0x55fb99fe9818
port 1 1 0x55fb99ff2008
port 1 2 0x55fb99ffa7f8
port 1 3 0x55fb9a002fe8
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x7fe337389010: add listener 0x7ffc401f7ca0
port 0 0 0x55fb99fe1028
port 1 0 0x55fb99fe9818
port 1 1 0x55fb99ff2008
port 1 2 0x55fb99ffa7f8
port 1 3 0x55fb9a002fe8
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7fe337389010: port config direction:1 monitor:0 control:0 mode:2 4
port 1 0 (nil)
port 1 1 (nil)
port 1 2 (nil)

[... output omitted ...]

[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x7fe337389010: set io 1 on port 0:0 0x7ffc401eb4b0
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x7fe337389010: use buffers 1 on port 1:0
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x7fe337389010: clear buffers 0x55fb99fe9800 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x7fe337389010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x7fe337389010: set io 1 on port 1:0 0x7ffc401eb480
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x7fe337389010: use buffers 1 on port 1:1
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x7fe337389010: clear buffers 0x55fb99ff1ff0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x7fe337389010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x7fe337389010: set io 1 on port 1:1 0x7ffc401eb488
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x7fe337389010: use buffers 1 on port 1:2
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x7fe337389010: clear buffers 0x55fb99ffa7e0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x7fe337389010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x7fe337389010: set io 1 on port 1:2 0x7ffc401eb490
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x7fe337389010: use buffers 1 on port 1:3
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x7fe337389010: clear buffers 0x55fb9a002fd0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x7fe337389010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x7fe337389010: set io 1 on port 1:3 0x7ffc401eb498
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x7fe337389010: use buffers 1 on port 1:4
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x7fe337389010: clear buffers 0x55fb9a00b7c0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x7fe337389010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x7fe337389010: set io 1 on port 1:4 0x7ffc401eb4a0
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x7fe337389010: use buffers 1 on port 1:5
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x7fe337389010: clear buffers 0x55fb9a013fb0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x7fe337389010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x7fe337389010: set io 1 on port 1:5 0x7ffc401eb4a8
[T] spa.audioconvert [audioconvert.c:3519 add_dst_remap_stage()] 0x7fe337389010: stage 0
[T] spa.audioconvert [audioconvert.c:3579 add_src_convert_stage()] 0x7fe337389010: stage 1
[T] spa.audioconvert [audioconvert.c:3668 add_channelmix_stage()] 0x7fe337389010: stage 2
[D] spa.audioconvert [audioconvert.c:3791 recalc_stages()] got 3 processing stages
[D] spa.audioconvert [audioconvert.c:1222 free_tmp()] free tmp 32768
[D] spa.resample [resample-native.c:238 impl_native_free()] native 0x7fe3373bfd70: free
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

[Full output (.gz)](output/x86_64-on-5.log.gz)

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

[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 2: 0.103733
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 3: 0.189808
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 4: 0.192949
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 5: 0.064270
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 6: -0.180953
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 7: 0.061580
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 8: -0.422407
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 9: -0.485030
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 10: 0.008796
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 11: 0.268687
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 12: 0.396646
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 13: 0.351427
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 14: -0.301037
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 9 15: -0.055627
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 0: -0.325943
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 1: 0.121958
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 2: -0.187558
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 3: -0.431306
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 4: -0.345044
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 5: 0.409942
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 6: -0.487287
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 7: 0.072862
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 8: 0.492031
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 9: 0.148793
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 10: -0.416985
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 11: 0.483683
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 12: 0.195903
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 13: -0.345200
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 14: -0.178422
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 10 15: -0.249601
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 0: -0.347384
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 1: -0.438718
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 2: 0.290349
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 3: 0.176059
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 4: -0.116401
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 5: 0.219109
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 6: 0.198121
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 7: -0.172075
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 8: 0.233644
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 9: 0.021065
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 10: -0.086152
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 11: -0.455759
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 12: 0.200537
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 13: 0.417908
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 14: 0.479721
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 15: 0.447022
[D][channelmix-ops.c:751 impl_channelmix_set_volume()] flags:00000000
got CPU flags 1035225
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
test test_f32_s16_sse2:
test test_f32d_s16_sse2:
test test_f32d_s16d_sse2:
test test_f32d_s16_avx2:
test test_s16_f32d:
test test_s16d_f32:
test test_s16_f32:
test test_s16d_f32d:
test test_s16_f32d_sse2:
test test_s16_f32d_avx2:
test test_f32_u32:
test test_f32d_u32:
test test_u32_f32d:
test test_u32_f32:
test test_f32_s32:
test test_f32d_s32:
test test_f32_s32d:
test test_f32d_s32d:
test test_f32d_s32_sse2:
test test_f32d_s32_avx2:
test test_s32_f32d:
test test_s32d_f32:
test test_s32_f32:
test test_s32d_f32d:
test test_s32_f32d_sse2:
test test_s32_f32d_avx2:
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
test test_s24_f32d_sse2:
test test_s24_f32d_ssse3:
test test_s24_f32d_sse41:
test test_s24_f32d_avx2:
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
got CPU flags 1035225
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
got CPU flags 1035225
c peaks min:-1.246093 max:1.249104
c peaks abs-max:1.249104
sse peaks min:-1.246093 max:1.249104
sse peaks abs-max:1.249104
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

[Full output (.gz)](output/x86_64-on-8.log.gz)

```text


-- test_find_delay

find_delay = 3.12345 (exact 3.1234)
find_delay = 3.12345 (exact 3.1234)


-- test_delay_copy (no prefill)

[I] spa.resample [resample-native.c:570 resample_native_init()] native 0x7fffeca1abd0: c:0.870000 q:4 w:0 in:48000 out:48000 gcd:48000 n_taps:56 n_phases:256 features:00000000:00000000
inp(512) = ...
out(485) = ...
inp(256) = -0.550196, -0.547245, -0.544245, -0.541196, -0.538099, -0.534953, -0.53176, -0.528519, -0.525232, -0.521898, -0.518518, -0.515093, -0.511622, -0.508107, -0.504548, -0.500945, -0.497298, -0.493609, -0.489877, -0.486103, -0.482288, -0.478431, -0.474534, -0.470597, -0.466621, -0.462605, -0.45855, -0.454458, -0.450327, -0.44616, -0.441955, -0.437715, -0.433439, -0.429128, -0.424782, -0.420402, -0.415988, -0.411541, -0.407061, -0.40255, -0.398006, -0.393432, -0.388827, -0.384192, -0.379528, -0.374834, -0.370112, -0.365363, -0.360585, -0.355781, -0.350951, -0.346095, -0.341214, -0.336308, -0.331378, -0.326424, -0.321447, -0.316448, -0.311427, -0.306384, -0.301321, -0.296237, -0.291134, -0.286011, -0.28087, -0.275711, -0.270534, -0.26534, -0.26013, -0.254904, -0.249663, -0.244407, -0.239137, -0.233853, -0.228556, -0.223247, -0.217926, -0.212593, -0.20725, -0.201897, -0.196533, -0.191161, -0.18578, -0.180391, -0.174995, -0.169592, -0.164182, -0.158767, -0.153346, -0.147922, -0.142492, -0.13706, -0.131624, -0.126186, -0.120746, -0.115305, -0.109862, -0.10442, -0.0989782, -0.0935373, -0.0880976, -0.0826601, -0.0772248, -0.0717927, -0.0663644, -0.06094, -0.0555205, -0.0501061, -0.0446976, -0.0392952, -0.0338998, -0.0285116, -0.0231315, -0.0177596, -0.0123968, -0.00704329, -0.0017, 0.00363303, 0.00895479, 0.0142653, 0.0195634, 0.0248493, 0.0301219, 0.0353811, 0.040626, 0.0458566, 0.0510718, 0.0562717, 0.0614553, 0.0666226, 0.0717729, 0.0769053, 0.08202, 0.087116, 0.0921932, 0.0972508, 0.102289, 0.107306, 0.112302, 0.117278, 0.122231, 0.127162, 0.132071, 0.136956, 0.141818, 0.146656, 0.151469, 0.156257, 0.161021, 0.165758, 0.170469, 0.175153, 0.179811, 0.184441, 0.189043, 0.193617, 0.198162, 0.202679, 0.207165, 0.211622, 0.216048, 0.220444, 0.224809, 0.229143, 0.233444, 0.237714, 0.241951, 0.246155, 0.250326, 0.254463, 0.258567, 0.262636, 0.26667, 0.27067, 0.274634, 0.278563, 0.282455, 0.286312, 0.290131, 0.293914, 0.29766, 0.301368, 0.305038, 0.308671, 0.312264, 0.315819, 0.319336, 0.322812, 0.32625, 0.329647, 0.333005, 0.336322, 0.339599, 0.342835, 0.34603, 0.349183, 0.352295, 0.355365, 0.358393, 0.361379, 0.364323, 0.367224, 0.370082, 0.372897, 0.375669, 0.378397, 0.381082, 0.383723, 0.38632, 0.388872, 0.391381, 0.393845, 0.396264, 0.398638, 0.400968, 0.403252, 0.405491, 0.407685, 0.409833, 0.411936, 0.413992, 0.416003, 0.417968, 0.419887, 0.421759, 0.423586, 0.425366, 0.427099, 0.428786, 0.430426, 0.43202, 0.433567, 0.435067, 0.43652, 0.437926, 0.439285, 0.440597, 0.441862, 0.44308, 0.444251, 0.445374, 0.44645, 0.44748, 0.448462, 0.449396, 0.450284, 0.451124, 0.451917, 0.452664, 0.453362, 0.454014, 0.454619, 0.455176, 0.455686, 0.45615, 0.456566, 


[... output omitted ...]


delay: expect = 28, got = 27.9999
[D] spa.resample [resample-native.c:238 impl_native_free()] native 0x7fffeca1abd0: free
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

[Full output (.gz)](output/x86_64-on-9.log.gz)

```text
[I] spa.resample [resample-native.c:570 resample_native_init()] native 0x7ffd6f4c0a30: c:0.870000 q:4 w:0 in:44100 out:44100 gcd:44100 n_taps:56 n_phases:256 features:00000000:00000000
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
[D] spa.resample [resample-native.c:238 impl_native_free()] native 0x7ffd6f4c0a20: free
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
228310502    	test_f32                         avx 	 samples 0, src 1
133333333    	test_f32                         c 	 samples 0, src 1
105932203    	test_f32                         sse 	 samples 0, src 1
515463917    	test_f32                         c 	 samples 0, src 2
220264317    	test_f32                         avx 	 samples 0, src 2
214132762    	test_f32                         sse 	 samples 0, src 2
507614213    	test_f32                         c 	 samples 0, src 4
222717149    	test_f32                         sse 	 samples 0, src 4
209643605    	test_f32                         avx 	 samples 0, src 4
561797752    	test_f32                         c 	 samples 0, src 6
195694716    	test_f32                         sse 	 samples 0, src 6
192678227    	test_f32                         avx 	 samples 0, src 6
584795321    	test_f32                         c 	 samples 0, src 8
118906064    	test_f32                         avx 	 samples 0, src 8
116279069    	test_f32                         sse 	 samples 0, src 8
578034682    	test_f32                         c 	 samples 0, src 11
112107623    	test_f32                         avx 	 samples 0, src 11
110864745    	test_f32                         sse 	 samples 0, src 11
245098039    	test_f32                         avx 	 samples 1, src 1
243902439    	test_f32                         sse 	 samples 1, src 1
228310502    	test_f32                         c 	 samples 1, src 1
287356321    	test_f32                         c 	 samples 1, src 2
203252032    	test_f32                         sse 	 samples 1, src 2
188323917    	test_f32                         avx 	 samples 1, src 2
229357798    	test_f32                         c 	 samples 1, src 4
150375939    	test_f32                         sse 	 samples 1, src 4
144508670    	test_f32                         avx 	 samples 1, src 4
184842883    	test_f32                         c 	 samples 1, src 6
135135135    	test_f32                         avx 	 samples 1, src 6
130548302    	test_f32                         sse 	 samples 1, src 6
148367952    	test_f32                         c 	 samples 1, src 8
92421441     	test_f32                         avx 	 samples 1, src 8
86355785     	test_f32                         sse 	 samples 1, src 8
150375939    	test_f32                         c 	 samples 1, src 11
79428117     	test_f32                         avx 	 samples 1, src 11
75357950     	test_f32                         sse 	 samples 1, src 11
17667844     	test_f32                         c 	 samples 12, src 11
16202203     	test_f32                         avx 	 samples 12, src 11
15840329     	test_f32                         sse 	 samples 12, src 11
76628352     	test_f32                         sse 	 samples 16, src 8
15921031     	test_f32                         c 	 samples 16, src 8
14626298     	test_f32                         avx 	 samples 16, src 8
35112359     	test_f32                         sse 	 samples 22, src 6
16334531     	test_f32                         c 	 samples 22, src 6
15817779     	test_f32                         avx 	 samples 22, src 6
116279069    	test_f32                         avx 	 samples 32, src 4
94607379     	test_f32                         sse 	 samples 32, src 4
15997440     	test_f32                         c 	 samples 32, src 4
12175818     	test_f32                         avx 	 samples 47, src 11
10863661     	test_f32                         sse 	 samples 47, src 11
5552470      	test_f32                         c 	 samples 47, src 11
120192307    	test_f32                         avx 	 samples 64, src 2
98522167     	test_f32                         sse 	 samples 64, src 2
13751375     	test_f32                         c 	 samples 64, src 2
41237113     	test_f32                         avx 	 samples 65, src 8
28019052     	test_f32                         sse 	 samples 65, src 8
5170898      	test_f32                         c 	 samples 65, src 8
23872045     	test_f32                         sse 	 samples 86, src 6
13886960     	test_f32                         avx 	 samples 86, src 6
5163422      	test_f32                         c 	 samples 86, src 6
137741046    	test_f32                         avx 	 samples 128, src 1
109890109    	test_f32                         c 	 samples 128, src 1
40950040     	test_f32                         sse 	 samples 128, src 1
47984644     	test_f32                         avx 	 samples 129, src 4
33534540     	test_f32                         sse 	 samples 129, src 4
4797313      	test_f32                         c 	 samples 129, src 4
47619047     	test_f32                         avx 	 samples 257, src 2
27995520     	test_f32                         sse 	 samples 257, src 2
4020100      	test_f32                         c 	 samples 257, src 2
4912315      	test_f32                         avx 	 samples 373, src 11
4217096      	test_f32                         sse 	 samples 373, src 11
743146       	test_f32                         c 	 samples 373, src 11
8975049      	test_f32                         avx 	 samples 512, src 8
4634564      	test_f32                         sse 	 samples 512, src 8
523812       	test_f32                         c 	 samples 512, src 8
63816209     	test_f32                         avx 	 samples 513, src 1
61124694     	test_f32                         c 	 samples 513, src 1
18191740     	test_f32                         sse 	 samples 513, src 1
6356470      	test_f32                         avx 	 samples 683, src 6
3867125      	test_f32                         sse 	 samples 683, src 6
718421       	test_f32                         c 	 samples 683, src 6
8361903      	test_f32                         avx 	 samples 1024, src 4
5054334      	test_f32                         sse 	 samples 1024, src 4
639030       	test_f32                         c 	 samples 1024, src 4
4872344      	test_f32                         sse 	 samples 2048, src 2
1856596      	test_f32                         avx 	 samples 2048, src 2
376585       	test_f32                         c 	 samples 2048, src 2
11644154     	test_f32                         avx 	 samples 4096, src 1
11524720     	test_f32                         sse 	 samples 4096, src 1
10980564     	test_f32                         c 	 samples 4096, src 1
176991150    	test_f64                         c 	 samples 0, src 1
176366843    	test_f64                         sse2 	 samples 0, src 1
408163265    	test_f64                         c 	 samples 0, src 2
224215246    	test_f64                         sse2 	 samples 0, src 2
454545454    	test_f64                         c 	 samples 0, src 4
211416490    	test_f64                         sse2 	 samples 0, src 4
497512437    	test_f64                         c 	 samples 0, src 6
202429149    	test_f64                         sse2 	 samples 0, src 6
497512437    	test_f64                         c 	 samples 0, src 8
128369704    	test_f64                         sse2 	 samples 0, src 8
495049504    	test_f64                         c 	 samples 0, src 11
113122171    	test_f64                         sse2 	 samples 0, src 11
239234449    	test_f64                         sse2 	 samples 1, src 1
236966824    	test_f64                         c 	 samples 1, src 1
280112044    	test_f64                         c 	 samples 1, src 2
190114068    	test_f64                         sse2 	 samples 1, src 2
251256281    	test_f64                         c 	 samples 1, src 4
148809523    	test_f64                         sse2 	 samples 1, src 4
219780219    	test_f64                         c 	 samples 1, src 6
125156445    	test_f64                         sse2 	 samples 1, src 6
164203612    	test_f64                         c 	 samples 1, src 8
84245998     	test_f64                         sse2 	 samples 1, src 8
150829562    	test_f64                         c 	 samples 1, src 11
76335877     	test_f64                         sse2 	 samples 1, src 11
18092998     	test_f64                         c 	 samples 12, src 11
15446400     	test_f64                         sse2 	 samples 12, src 11
47169811     	test_f64                         sse2 	 samples 16, src 8
16545334     	test_f64                         c 	 samples 16, src 8
31397174     	test_f64                         sse2 	 samples 22, src 6
16474464     	test_f64                         c 	 samples 22, src 6
59701492     	test_f64                         sse2 	 samples 32, src 4
16041065     	test_f64                         c 	 samples 32, src 4
5795757      	test_f64                         sse2 	 samples 47, src 11
1033153      	test_f64                         c 	 samples 47, src 11
61881188     	test_f64                         sse2 	 samples 64, src 2
14345144     	test_f64                         c 	 samples 64, src 2
12464165     	test_f64                         sse2 	 samples 65, src 8
2809935      	test_f64                         c 	 samples 65, src 8
12768130     	test_f64                         sse2 	 samples 86, src 6
5490885      	test_f64                         c 	 samples 86, src 6
85034013     	test_f64                         sse2 	 samples 128, src 1
84745762     	test_f64                         c 	 samples 128, src 1
7867201      	test_f64                         sse2 	 samples 129, src 4
4799385      	test_f64                         c 	 samples 129, src 4
16630633     	test_f64                         sse2 	 samples 257, src 2
4124221      	test_f64                         c 	 samples 257, src 2
2242353      	test_f64                         sse2 	 samples 373, src 11
705228       	test_f64                         c 	 samples 373, src 11
2027328      	test_f64                         sse2 	 samples 512, src 8
523590       	test_f64                         c 	 samples 512, src 8
35186488     	test_f64                         c 	 samples 513, src 1
34458993     	test_f64                         sse2 	 samples 513, src 1
1819968      	test_f64                         sse2 	 samples 683, src 6
750857       	test_f64                         c 	 samples 683, src 6
1929645      	test_f64                         sse2 	 samples 1024, src 4
588294       	test_f64                         c 	 samples 1024, src 4
2494574      	test_f64                         sse2 	 samples 2048, src 2
535960       	test_f64                         c 	 samples 2048, src 2
4919323      	test_f64                         sse2 	 samples 4096, src 1
2208968      	test_f64                         c 	 samples 4096, src 1
118343195    	test_s16                         c 	 samples 0, src 1
476190476    	test_s16                         c 	 samples 0, src 2
438596491    	test_s16                         c 	 samples 0, src 4
469483568    	test_s16                         c 	 samples 0, src 6
480769230    	test_s16                         c 	 samples 0, src 8
478468899    	test_s16                         c 	 samples 0, src 11
250000000    	test_s16                         c 	 samples 1, src 1
242718446    	test_s16                         c 	 samples 1, src 2
219780219    	test_s16                         c 	 samples 1, src 4
159489633    	test_s16                         c 	 samples 1, src 6
142857142    	test_s16                         c 	 samples 1, src 8
149031296    	test_s16                         c 	 samples 1, src 11
10095911     	test_s16                         c 	 samples 12, src 11
10209290     	test_s16                         c 	 samples 16, src 8
9628345      	test_s16                         c 	 samples 22, src 6
11189437     	test_s16                         c 	 samples 32, src 4
4636498      	test_s16                         c 	 samples 47, src 11
10267994     	test_s16                         c 	 samples 64, src 2
4315553      	test_s16                         c 	 samples 65, src 8
3953506      	test_s16                         c 	 samples 86, src 6
46598322     	test_s16                         c 	 samples 128, src 1
3506926      	test_s16                         c 	 samples 129, src 4
2391829      	test_s16                         c 	 samples 257, src 2
490691       	test_s16                         c 	 samples 373, src 11
583464       	test_s16                         c 	 samples 512, src 8
60790273     	test_s16                         c 	 samples 513, src 1
521324       	test_s16                         c 	 samples 683, src 6
211665       	test_s16                         c 	 samples 1024, src 4
312600       	test_s16                         c 	 samples 2048, src 2
6161049      	test_s16                         c 	 samples 4096, src 1
139860139    	test_s24                         c 	 samples 0, src 1
392156862    	test_s24                         c 	 samples 0, src 2
450450450    	test_s24                         c 	 samples 0, src 4
490196078    	test_s24                         c 	 samples 0, src 6
507614213    	test_s24                         c 	 samples 0, src 8
505050505    	test_s24                         c 	 samples 0, src 11
193798449    	test_s24                         c 	 samples 1, src 1
150829562    	test_s24                         c 	 samples 1, src 2
148148148    	test_s24                         c 	 samples 1, src 4
121951219    	test_s24                         c 	 samples 1, src 6
101214574    	test_s24                         c 	 samples 1, src 8
80192461     	test_s24                         c 	 samples 1, src 11
3053341      	test_s24                         c 	 samples 12, src 11
7071135      	test_s24                         c 	 samples 16, src 8
7544892      	test_s24                         c 	 samples 22, src 6
1260001      	test_s24                         c 	 samples 32, src 4
1363884      	test_s24                         c 	 samples 47, src 11
1266784      	test_s24                         c 	 samples 64, src 2
487757       	test_s24                         c 	 samples 65, src 8
1203861      	test_s24                         c 	 samples 86, src 6
95510983     	test_s24                         c 	 samples 128, src 1
1560062      	test_s24                         c 	 samples 129, src 4
1415568      	test_s24                         c 	 samples 257, src 2
281384       	test_s24                         c 	 samples 373, src 11
267897       	test_s24                         c 	 samples 512, src 8
65746219     	test_s24                         c 	 samples 513, src 1
191421       	test_s24                         c 	 samples 683, src 6
178412       	test_s24                         c 	 samples 1024, src 4
127139       	test_s24                         c 	 samples 2048, src 2
4724558      	test_s24                         c 	 samples 4096, src 1
102354145    	test_s24_32                      c 	 samples 0, src 1
425531914    	test_s24_32                      c 	 samples 0, src 2
452488687    	test_s24_32                      c 	 samples 0, src 4
480769230    	test_s24_32                      c 	 samples 0, src 6
505050505    	test_s24_32                      c 	 samples 0, src 8
495049504    	test_s24_32                      c 	 samples 0, src 11
219780219    	test_s24_32                      c 	 samples 1, src 1
120772946    	test_s24_32                      c 	 samples 1, src 2
240963855    	test_s24_32                      c 	 samples 1, src 4
187265917    	test_s24_32                      c 	 samples 1, src 6
145985401    	test_s24_32                      c 	 samples 1, src 8
150829562    	test_s24_32                      c 	 samples 1, src 11
18362100     	test_s24_32                      c 	 samples 12, src 11
14721036     	test_s24_32                      c 	 samples 16, src 8
13068478     	test_s24_32                      c 	 samples 22, src 6
12874983     	test_s24_32                      c 	 samples 32, src 4
1190093      	test_s24_32                      c 	 samples 47, src 11
10340192     	test_s24_32                      c 	 samples 64, src 2
4331441      	test_s24_32                      c 	 samples 65, src 8
3960552      	test_s24_32                      c 	 samples 86, src 6
36337209     	test_s24_32                      c 	 samples 128, src 1
3543586      	test_s24_32                      c 	 samples 129, src 4
2775079      	test_s24_32                      c 	 samples 257, src 2
374461       	test_s24_32                      c 	 samples 373, src 11
557332       	test_s24_32                      c 	 samples 512, src 8
57770075     	test_s24_32                      c 	 samples 513, src 1
441479       	test_s24_32                      c 	 samples 683, src 6
372329       	test_s24_32                      c 	 samples 1024, src 4
302255       	test_s24_32                      c 	 samples 2048, src 2
10681478     	test_s24_32                      c 	 samples 4096, src 1
127551020    	test_s32                         c 	 samples 0, src 1
400000000    	test_s32                         c 	 samples 0, src 2
452488687    	test_s32                         c 	 samples 0, src 4
497512437    	test_s32                         c 	 samples 0, src 6
480769230    	test_s32                         c 	 samples 0, src 8
495049504    	test_s32                         c 	 samples 0, src 11
215982721    	test_s32                         c 	 samples 1, src 1
251889168    	test_s32                         c 	 samples 1, src 2
239234449    	test_s32                         c 	 samples 1, src 4
186219739    	test_s32                         c 	 samples 1, src 6
145985401    	test_s32                         c 	 samples 1, src 8
158478605    	test_s32                         c 	 samples 1, src 11
16033349     	test_s32                         c 	 samples 12, src 11
14830194     	test_s32                         c 	 samples 16, src 8
13092432     	test_s32                         c 	 samples 22, src 6
12841916     	test_s32                         c 	 samples 32, src 4
4762131      	test_s32                         c 	 samples 47, src 11
10044194     	test_s32                         c 	 samples 64, src 2
4353125      	test_s32                         c 	 samples 65, src 8
4007694      	test_s32                         c 	 samples 86, src 6
36832412     	test_s32                         c 	 samples 128, src 1
3534193      	test_s32                         c 	 samples 129, src 4
2769162      	test_s32                         c 	 samples 257, src 2
395994       	test_s32                         c 	 samples 373, src 11
583226       	test_s32                         c 	 samples 512, src 8
61387354     	test_s32                         c 	 samples 513, src 1
534939       	test_s32                         c 	 samples 683, src 6
460494       	test_s32                         c 	 samples 1024, src 4
169006       	test_s32                         c 	 samples 2048, src 2
2828454      	test_s32                         c 	 samples 4096, src 1
134228187    	test_s8                          c 	 samples 0, src 1
471698113    	test_s8                          c 	 samples 0, src 2
500000000    	test_s8                          c 	 samples 0, src 4
581395348    	test_s8                          c 	 samples 0, src 6
588235294    	test_s8                          c 	 samples 0, src 8
578034682    	test_s8                          c 	 samples 0, src 11
70472163     	test_s8                          c 	 samples 1, src 1
242130750    	test_s8                          c 	 samples 1, src 2
222717149    	test_s8                          c 	 samples 1, src 4
188323917    	test_s8                          c 	 samples 1, src 6
150375939    	test_s8                          c 	 samples 1, src 8
140252454    	test_s8                          c 	 samples 1, src 11
15605493     	test_s8                          c 	 samples 12, src 11
13914011     	test_s8                          c 	 samples 16, src 8
12074378     	test_s8                          c 	 samples 22, src 6
12250398     	test_s8                          c 	 samples 32, src 4
3934529      	test_s8                          c 	 samples 47, src 11
9793360      	test_s8                          c 	 samples 64, src 2
3848225      	test_s8                          c 	 samples 65, src 8
3643916      	test_s8                          c 	 samples 86, src 6
211864406    	test_s8                          c 	 samples 128, src 1
862671       	test_s8                          c 	 samples 129, src 4
2680102      	test_s8                          c 	 samples 257, src 2
514509       	test_s8                          c 	 samples 373, src 11
485314       	test_s8                          c 	 samples 512, src 8
129032258    	test_s8                          c 	 samples 513, src 1
366591       	test_s8                          c 	 samples 683, src 6
235665       	test_s8                          c 	 samples 1024, src 4
223957       	test_s8                          c 	 samples 2048, src 2
12990387     	test_s8                          c 	 samples 4096, src 1
75414781     	test_u24                         c 	 samples 0, src 1
334448160    	test_u24                         c 	 samples 0, src 2
354609929    	test_u24                         c 	 samples 0, src 4
363636363    	test_u24                         c 	 samples 0, src 6
375939849    	test_u24                         c 	 samples 0, src 8
378787878    	test_u24                         c 	 samples 0, src 11
178253119    	test_u24                         c 	 samples 1, src 1
115207373    	test_u24                         c 	 samples 1, src 2
101419878    	test_u24                         c 	 samples 1, src 4
89126559     	test_u24                         c 	 samples 1, src 6
83682008     	test_u24                         c 	 samples 1, src 8
79554494     	test_u24                         c 	 samples 1, src 11
1329062      	test_u24                         c 	 samples 12, src 11
6109481      	test_u24                         c 	 samples 16, src 8
4053506      	test_u24                         c 	 samples 22, src 6
7253735      	test_u24                         c 	 samples 32, src 4
2151277      	test_u24                         c 	 samples 47, src 11
5410669      	test_u24                         c 	 samples 64, src 2
2046622      	test_u24                         c 	 samples 65, src 8
1956755      	test_u24                         c 	 samples 86, src 6
106723585    	test_u24                         c 	 samples 128, src 1
1789741      	test_u24                         c 	 samples 129, src 4
1408490      	test_u24                         c 	 samples 257, src 2
275710       	test_u24                         c 	 samples 373, src 11
231107       	test_u24                         c 	 samples 512, src 8
69492703     	test_u24                         c 	 samples 513, src 1
245954       	test_u24                         c 	 samples 683, src 6
169528       	test_u24                         c 	 samples 1024, src 4
178919       	test_u24                         c 	 samples 2048, src 2
13927576     	test_u24                         c 	 samples 4096, src 1
119760479    	test_u24_32                      c 	 samples 0, src 1
485436893    	test_u24_32                      c 	 samples 0, src 2
518134715    	test_u24_32                      c 	 samples 0, src 4
540540540    	test_u24_32                      c 	 samples 0, src 6
584795321    	test_u24_32                      c 	 samples 0, src 8
584795321    	test_u24_32                      c 	 samples 0, src 11
240963855    	test_u24_32                      c 	 samples 1, src 1
207468879    	test_u24_32                      c 	 samples 1, src 2
225225225    	test_u24_32                      c 	 samples 1, src 4
193798449    	test_u24_32                      c 	 samples 1, src 6
136612021    	test_u24_32                      c 	 samples 1, src 8
151285930    	test_u24_32                      c 	 samples 1, src 11
17497812     	test_u24_32                      c 	 samples 12, src 11
14645577     	test_u24_32                      c 	 samples 16, src 8
12899896     	test_u24_32                      c 	 samples 22, src 6
12517211     	test_u24_32                      c 	 samples 32, src 4
4490950      	test_u24_32                      c 	 samples 47, src 11
9066183      	test_u24_32                      c 	 samples 64, src 2
4276062      	test_u24_32                      c 	 samples 65, src 8
3980891      	test_u24_32                      c 	 samples 86, src 6
105932203    	test_u24_32                      c 	 samples 128, src 1
3494182      	test_u24_32                      c 	 samples 129, src 4
2497689      	test_u24_32                      c 	 samples 257, src 2
517247       	test_u24_32                      c 	 samples 373, src 11
366392       	test_u24_32                      c 	 samples 512, src 8
61162079     	test_u24_32                      c 	 samples 513, src 1
535051       	test_u24_32                      c 	 samples 683, src 6
396342       	test_u24_32                      c 	 samples 1024, src 4
322695       	test_u24_32                      c 	 samples 2048, src 2
11020498     	test_u24_32                      c 	 samples 4096, src 1
110253583    	test_u32                         c 	 samples 0, src 1
487804878    	test_u32                         c 	 samples 0, src 2
515463917    	test_u32                         c 	 samples 0, src 4
561797752    	test_u32                         c 	 samples 0, src 6
588235294    	test_u32                         c 	 samples 0, src 8
588235294    	test_u32                         c 	 samples 0, src 11
226244343    	test_u32                         c 	 samples 1, src 1
236406619    	test_u32                         c 	 samples 1, src 2
193050193    	test_u32                         c 	 samples 1, src 4
205761316    	test_u32                         c 	 samples 1, src 6
174825174    	test_u32                         c 	 samples 1, src 8
150375939    	test_u32                         c 	 samples 1, src 11
18132366     	test_u32                         c 	 samples 12, src 11
14398848     	test_u32                         c 	 samples 16, src 8
12786088     	test_u32                         c 	 samples 22, src 6
12683916     	test_u32                         c 	 samples 32, src 4
4533091      	test_u32                         c 	 samples 47, src 11
9306654      	test_u32                         c 	 samples 64, src 2
4304222      	test_u32                         c 	 samples 65, src 8
3939644      	test_u32                         c 	 samples 86, src 6
87108013     	test_u32                         c 	 samples 128, src 1
3520259      	test_u32                         c 	 samples 129, src 4
2516989      	test_u32                         c 	 samples 257, src 2
494552       	test_u32                         c 	 samples 373, src 11
494765       	test_u32                         c 	 samples 512, src 8
61162079     	test_u32                         c 	 samples 513, src 1
394908       	test_u32                         c 	 samples 683, src 6
337720       	test_u32                         c 	 samples 1024, src 4
293228       	test_u32                         c 	 samples 2048, src 2
10938525     	test_u32                         c 	 samples 4096, src 1
138312586    	test_u8                          c 	 samples 0, src 1
130548302    	test_u8                          c 	 samples 0, src 1
483091787    	test_u8                          c 	 samples 0, src 2
454545454    	test_u8                          c 	 samples 0, src 2
515463917    	test_u8                          c 	 samples 0, src 4
495049504    	test_u8                          c 	 samples 0, src 4
568181818    	test_u8                          c 	 samples 0, src 6
564971751    	test_u8                          c 	 samples 0, src 6
537634408    	test_u8                          c 	 samples 0, src 8
534759358    	test_u8                          c 	 samples 0, src 8
591715976    	test_u8                          c 	 samples 0, src 11
588235294    	test_u8                          c 	 samples 0, src 11
253164556    	test_u8                          c 	 samples 1, src 1
217864923    	test_u8                          c 	 samples 1, src 1
279329608    	test_u8                          c 	 samples 1, src 2
261780104    	test_u8                          c 	 samples 1, src 2
250000000    	test_u8                          c 	 samples 1, src 4
231481481    	test_u8                          c 	 samples 1, src 4
202839756    	test_u8                          c 	 samples 1, src 6
197628458    	test_u8                          c 	 samples 1, src 6
140252454    	test_u8                          c 	 samples 1, src 8
139470013    	test_u8                          c 	 samples 1, src 8
164473684    	test_u8                          c 	 samples 1, src 11
155763239    	test_u8                          c 	 samples 1, src 11
18450184     	test_u8                          c 	 samples 12, src 11
16891891     	test_u8                          c 	 samples 12, src 11
15358623     	test_u8                          c 	 samples 16, src 8
14503263     	test_u8                          c 	 samples 16, src 8
14801657     	test_u8                          c 	 samples 22, src 6
13904338     	test_u8                          c 	 samples 22, src 6
14509576     	test_u8                          c 	 samples 32, src 4
12724265     	test_u8                          c 	 samples 32, src 4
4766898      	test_u8                          c 	 samples 47, src 11
4189183      	test_u8                          c 	 samples 47, src 11
12470382     	test_u8                          c 	 samples 64, src 2
9315323      	test_u8                          c 	 samples 64, src 2
4341973      	test_u8                          c 	 samples 65, src 8
2888253      	test_u8                          c 	 samples 65, src 8
4000800      	test_u8                          c 	 samples 86, src 6
3303819      	test_u8                          c 	 samples 86, src 6
59559261     	test_u8                          c 	 samples 128, src 1
56242969     	test_u8                          c 	 samples 128, src 1
4096010      	test_u8                          c 	 samples 129, src 4
3512469      	test_u8                          c 	 samples 129, src 4
3528332      	test_u8                          c 	 samples 257, src 2
2517433      	test_u8                          c 	 samples 257, src 2
534362       	test_u8                          c 	 samples 373, src 11
394166       	test_u8                          c 	 samples 373, src 11
504986       	test_u8                          c 	 samples 512, src 8
238901       	test_u8                          c 	 samples 512, src 8
99800399     	test_u8                          c 	 samples 513, src 1
79176563     	test_u8                          c 	 samples 513, src 1
491139       	test_u8                          c 	 samples 683, src 6
409962       	test_u8                          c 	 samples 683, src 6
439678       	test_u8                          c 	 samples 1024, src 4
406137       	test_u8                          c 	 samples 1024, src 4
248596       	test_u8                          c 	 samples 2048, src 2
232335       	test_u8                          c 	 samples 2048, src 2
31466331     	test_u8                          c 	 samples 4096, src 1
19627085     	test_u8                          c 	 samples 4096, src 1
got get CPU flags 1035225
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
test_f32_0_sse
test_f32_1_sse
test_f32_4_sse
test_f32_0_avx
test_f32_1_avx
test_f32_4_avx
test_f64_0
test_f64_1
test_f64_4
test_f64_0_sse2
test_f64_1_sse2
test_f64_4_sse2
got get CPU flags 1035225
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

Not run. Requires an isolated capture graph and a defined stress workload.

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
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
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
10 elapsed 4408135 count 100000 = 22685330/sec
10 sort elapsed 104997
10 elapsed 4483816 count 100000 = 22302431/sec 0.956680 speedup
20 elapsed 6761077 count 100000 = 14790542/sec
20 sort elapsed 364326
20 elapsed 5831761 count 100000 = 17147479/sec 1.078595 speedup
50 elapsed 11420900 count 100000 = 8755877/sec
50 sort elapsed 70064
50 elapsed 7041055 count 100000 = 14202417/sec 1.604036 speedup
100 elapsed 19316542 count 100000 = 5176910/sec
100 sort elapsed 236387
100 elapsed 8240430 count 100000 = 12135289/sec 2.272814 speedup
1000 elapsed 166182715 count 100000 = 601747/sec
1000 sort elapsed 265765
1000 elapsed 12017880 count 100000 = 8320935/sec 13.503297 speedup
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
test_builder() : elapsed 631424815 count 10000000 = 15837198/sec
test_builder2() : elapsed 1000000148 count 5690290 = 5690289/sec
test_parse() : elapsed 477260018 count 10000000 = 20952938/sec
test_parser() : elapsed 771439215 count 10000000 = 12962784/sec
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
writer started on cpu: 3
reader started on cpu: 2
read 2147483772, written 2147483772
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
