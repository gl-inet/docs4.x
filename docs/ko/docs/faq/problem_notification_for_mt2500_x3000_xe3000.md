# GL-MT2500/GL-X3000/GL-XE3000 문제 안내 {#problem-notification-for-gl-mt2500gl-x3000gl-xe3000}

**최종 업데이트: 2026년 11월 11일**

이 알려진 문제는 특정 생산 배치의 기기에만 영향을 줍니다. 2025년 7월 1일 이후(당일 포함)에 주문한 기기는 새 생산 배치에 속할 가능성이 높으며, U-Boot 부트로더 업데이트가 필요하지 않습니다.

기기가 어느 생산 배치에 속하는지 확실하지 않다면 변경 작업을 하기 전에 다음 정보를 [support@gl-inet.com](mailto:support@gl-inet.com)으로 보내세요.

- 라우터 모델 및 펌웨어 버전
- 기기의 MAC 주소
- 문제에 대한 설명(문제가 발생했을 때 수행 중이던 작업 포함), 오류 메시지 및 이미 시도한 문제 해결 단계

지원팀에서 생산 배치를 확인하고 상황에 맞는 문제 해결 방법을 안내해 드리겠습니다.

---

아래의 기존 공지는 참고용으로 유지합니다. 해당 업그레이드 절차는 영향을 받는 생산 배치에만 적용됩니다. 기기가 영향을 받는지 확실하지 않다면 변경 작업을 하기 전에 위 안내에 따라 지원팀에 문의하세요.

**게시일: 2025년 3월 26일**

GL.iNet 고객 여러분께,

이 공지는 GL-MT2500/GL-X3000/GL-XE3000 기기의 부팅 실패 및 U-Boot를 통한 펌웨어 복구 문제에 관한 안내입니다. 이 문제는 일부 매개변수가 잘못 정의된 소프트웨어 결함으로 인해 라우터가 비정상적으로 작동하면서 발생했습니다. 그 결과, 이 문제가 라우터의 사용 수명을 어느 정도 단축할 수 있다고 판단했으며, 이에 대해 진심으로 사과드립니다.

이 문제를 완전히 해결하기 위해 GL-MT2500, GL-X3000 및 GL-XE3000의 모든 사용자에게 U-Boot 부트로더 업그레이드와 펌웨어 업그레이드를 모두 수행할 것을 강력히 권장합니다. 두 업그레이드 절차 모두 필수이며 생략해서는 안 됩니다.

기기를 이미 최신 펌웨어로 업그레이드했더라도 잠재적인 문제를 방지하려면 U-Boot 부트로더 업그레이드를 반드시 수행해야 합니다. U-Boot 부트로더 업그레이드를 완료한 후 최신 펌웨어가 이미 설치되어 있다면 펌웨어를 다시 설치하는 단계는 건너뛰어도 됩니다.

Chrome 또는 Microsoft Edge를 사용하여 업그레이드하세요. Mozilla/Firefox는 사용하지 마세요.

## GL-MT2500 {#gl-mt2500}

1. U-Boot 부트로더를 업데이트하세요.

    [uboot-mt2500-20250224.bin](https://github.com/gl-inet/mt798x-boot/blob/main/bin/uboot-mt2500-20250224-md5-74286e770cfb041b611d80d4adaef189.bin){target="_blank"}을 다운로드한 다음 [U-Boot 부트로더를 업데이트하세요](upgrade_uboot_version.md).

2. 펌웨어를 업그레이드하세요.

    [라우터의 최신 펌웨어](https://dl.gl-inet.com/router/mt2500/stable){target="_blank"}를 다운로드한 다음 [라우터의 펌웨어를 업그레이드하세요](../tutorials/how_to_upgrade_downgrade_router.md).

## GL-X3000 {#gl-x3000}

1. U-Boot 부트로더를 업데이트하세요.

    [uboot-x3000-20250225.bin](https://github.com/gl-inet/mt798x-boot/blob/main/bin/uboot-x3000-20250225-md5-c9d7b2fd2451adbc0bb126e2d9729e87.bin){target="_blank"}을 다운로드한 다음 [U-Boot 부트로더를 업데이트하세요](upgrade_uboot_version.md).

2. 펌웨어를 업그레이드하세요.

    [라우터의 최신 펌웨어](https://dl.gl-inet.com/router/x3000/stable){target="_blank"}를 다운로드한 다음 [라우터의 펌웨어를 업그레이드하세요](../tutorials/how_to_upgrade_downgrade_router.md).


## GL-XE3000 {#gl-xe3000}

1. U-Boot 부트로더를 업데이트하세요.

    [uboot-xe3000-20250225.bin](https://github.com/gl-inet/mt798x-boot/blob/main/bin/uboot-xe3000-20250225-md5-05fadd9da27314d41dbadc6fbd239b3d.bin){target="_blank"}을 다운로드한 다음 [U-Boot 부트로더를 업데이트하세요](upgrade_uboot_version.md).

2. 펌웨어를 업그레이드하세요.

    [라우터의 최신 펌웨어](https://dl.gl-inet.com/router/xe3000/stable){target="_blank"}를 다운로드한 다음 [라우터의 펌웨어를 업그레이드하세요](../tutorials/how_to_upgrade_downgrade_router.md).

<br>
이 문제로 불편을 드린 점 진심으로 사과드립니다. 앞으로 더욱 세심한 주의를 기울여 제품과 펌웨어를 개선하겠습니다.

현재 해당 라우터를 보유한 고객에게는 보증 기간을 무상으로 1년 연장해 드립니다. 문제가 발생하면 언제든지 지원팀에 문의하세요.

업그레이드 후에도 문제가 지속되면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 지원팀에 문의하세요. 새 제품으로 무상 교체해 드리겠습니다.

보내주신 신뢰와 성원에 깊이 감사드립니다.

<br>
감사합니다.  
GL.iNet 팀  
2025년 3월 26일
