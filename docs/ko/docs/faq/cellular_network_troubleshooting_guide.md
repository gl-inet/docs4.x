# 셀룰러 네트워크 문제 해결 가이드 {#cellular-network-troubleshooting-guide}

셀룰러 연결을 설정할 수 없다면 다음 사항을 확인하세요.

??? "장치 하드웨어 확인"

    **1.1** 장치에 맞는 표준 전원 어댑터를 사용하세요. 비표준 전원 어댑터를 사용하면 전원 공급이 부족할 수 있습니다.
    
    **1.2** 웹 관리 패널에 **Modem name**, **IMEI**, **SIM ICCID**가 표시되는지 확인하세요.

    ![모뎀 이름](https://static.gl-inet.com/docs/router/en/4/faq/cellular_troubleshoot/no_sim.png){class="glboxshadow"}
    
    펌웨어 v4.8 이상에서는 **View More Information**을 클릭하여 SIM ICCID를 확인하세요.

    이 정보가 표시되지 않으면 라우터를 다시 시작하세요. 그래도 모뎀 이름과 IMEI가 인식되지 않으면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 문의하세요.
    
    **1.3** **View More**를 클릭하여 **Cells Info**를 확인하고 신호가 안정적인지 확인하세요. 신호가 매우 약하면 안테나가 올바르게 설치되어 있는지 확인하거나 라우터를 신호가 양호한 곳으로 옮겨 다시 테스트하세요.

    ![셀 정보](https://static.gl-inet.com/docs/router/en/4/faq/cellular_troubleshoot/cells_info.png){class="glboxshadow"}
    
    **1.4** **View More**를 클릭하여 장치에서 지원하는 주파수 대역이 해당 지역과 호환되는지 확인하세요.

    ![주파수 대역](https://static.gl-inet.com/docs/router/en/4/faq/cellular_troubleshoot/frequency_band.png){class="glboxshadow"}

??? "소프트웨어 설정 확인"

    **2.1** 웹 관리 패널에 로그인하여 셀룰러 연결 프로그램이 시작되었는지 확인하세요. **Abort**를 클릭한 다음 **Connect**를 클릭할 수도 있습니다.
    
    ![](https://static.gl-inet.com/docs/router/en/4/faq/cellular_troubleshoot/2.png){class="glboxshadow gl-90-desktop"}
    
    **2.2** 일부 통신사는 연결에 **3G 프로토콜**을 요구할 수 있습니다. 3G 프로토콜로 전환한 후 다시 테스트하세요.

    펌웨어 v4.7 이하에서는 **Manual Setup** -> **Protocol**로 이동하여 **3G**를 선택한 다음 **Apply**를 클릭하세요.
    
    ![](https://static.gl-inet.com/docs/router/en/4/faq/cellular_troubleshoot/3.png){class="glboxshadow gl-90-desktop"}
    
    ![](https://static.gl-inet.com/docs/router/en/4/faq/cellular_troubleshoot/4.png){class="glboxshadow gl-90-desktop"}

    펌웨어 v4.8 이상에서는 **SIM Card Settings** -> **Protocol**로 이동하여 **3G**를 선택한 다음 **Apply**를 클릭하세요.

    ![](https://static.gl-inet.com/docs/router/en/4/faq/cellular_troubleshoot/sim_settings_protocol.png){class="glboxshadow gl-90-desktop"}

    장치가 자동으로 다시 연결됩니다. 몇 분 정도 기다린 후 연결에 성공했는지 확인하세요.

    **2.3** 일부 SIM 카드에는 특정 APN이 필요합니다. SIM 카드가 등록되지 않으면 통신사에 문의하여 제한 사항이 있는지 확인하세요. 필요한 경우 라우터에 올바른 APN을 설정한 다음 **Apply**를 클릭하세요.

    ![](https://static.gl-inet.com/docs/router/en/4/faq/cellular_troubleshoot/sim_settings_apn.png){class="glboxshadow gl-90-desktop"}
    
    **2.4** **Band Masking**을 활성화하고 다시 테스트하세요. 펌웨어 v4.7 이하는 [이 링크](../interface_guide/internet_cellular_v4.7.md#band-masking)를 참조하세요. 펌웨어 v4.8 이상은 [이 링크](../interface_guide/internet_cellular.md#band-masking)를 참조하세요.

    **2.5** 기지국을 고정하거나 고정을 해제한 후 다시 테스트하세요. 이 기능은 GL-E5800 (Mudi 7), GL-X3000 (Spitz AX), GL-XE3000 (Puli AX), GL-X2000 (Spitz Plus)에서 사용할 수 있습니다. GL-X2000 (Spitz Plus)는 펌웨어 v4.7 이상에서 이 기능을 지원합니다. 자세한 지침은 [여기](../interface_guide/internet_cellular.md#lock-tower)를 클릭하세요.

    특정 기지국으로 고정하면 라우터가 품질이 좋은 네트워크 자원을 이용하고 안정적인 셀룰러 연결을 유지할 수 있습니다.
    
    하지만 기지국을 고정하면 라우터를 새 위치로 옮기더라도 재부팅 후 해당 기지국에 계속 다시 연결하려고 시도합니다. 이로 인해 라우터가 셀룰러 네트워크에 자동으로 연결되지 않을 수 있습니다. 이 경우 라우터의 웹 관리 패널에서 현재 기지국 고정을 해제하거나 새 기지국으로 수동 고정할 수 있습니다.

    **참고:**   
    1. 고정된 기지국은 통신사와 장치에서 지원하는 주파수 대역과 일치해야 합니다. 그렇지 않으면 연결에 실패할 수 있습니다.  
    2. 라우터의 셀룰러 모듈에서는 International Data Roaming이 기본적으로 활성화되어 있습니다. 이 옵션을 비활성화하면 SIM 카드의 인터넷 접속이 끊길 수 있으므로 활성화 상태로 유지하세요.

??? "SIM 호환성 확인"
    
    **3.1** SIM 호환성을 확인하세요. GL.iNet의 북미용 셀룰러 라우터 모델은 IoT 인증을 받았습니다. 하지만 반드시 IoT SIM 카드를 사용해야 한다는 뜻은 아닙니다. 일반 소비자용 SIM 카드도 호환될 수 있습니다. 어떤 유형의 SIM을 사용해야 할지 확실하지 않으면 통신사에 문의하세요.
    
    일반적인 SIM 유형으로는 데이터 전용, 데이터 전용 + 음성, IoT, 핫스팟이 있습니다. IoT 또는 핫스팟 SIM 카드를 사용하는 것이 좋습니다. 데이터 전용 또는 데이터 전용 + 음성 SIM 카드는 작동이 보장되지 않습니다.
    
    **3.2** 일부 SIM 카드는 먼저 활성화해야 합니다. SIM 카드를 휴대폰에 삽입했을 때 인터넷에 접속할 수 있는지 확인한 다음 라우터로 옮기세요.
    
    **3.3** 일부 맞춤형 SIM 카드는 휴대폰이나 특정 장치에서만 사용할 수 있습니다. SIM 카드가 특정 장치에만 사용하도록 잠겨 있는지 확인하세요.
    
    **3.4** 미국의 일부 주나 도시(예: 시애틀의 AT&T)에서는 장치의 IMEI를 통신사에 등록해야 할 수 있습니다. 등록 여부가 확실하지 않으면 통신사에 문의하세요.
    
    **3.5** 웹 관리 패널에 "SIM card not registered"가 표시되면 먼저 위 단계를 시도하세요.

    라우터의 전원을 끄고 SIM 카드를 삽입한 다음 라우터를 다시 시작하는 것이 좋습니다. 일부 모델은 핫 스와핑을 지원하지 않으므로 전원이 켜진 상태에서 SIM 카드를 삽입하면 인식하지 못할 수 있습니다.

    모든 안테나가 올바르게 설치되어 있는지 확인한 다음 셀룰러 신호가 강한 야외에서 다시 테스트하세요. 신호가 약하면 SIM 카드가 네트워크에 등록되지 않을 수 있습니다.

    문제가 계속되면 SIM 카드가 라우터와 호환되지 않을 수 있습니다. 추가 지원은 통신사에 문의하세요.

    통신사에서 SIM 카드와 관련된 문제가 아니라고 확인한 경우 [support@gl-inet.com](mailto:support@gl-inet.com)으로 지원팀에 문의하세요.

    **3.6** SIM 카드가 등록되어 IP 주소를 받았지만 인터넷에 접속할 수 없다면(업로드는 되지만 다운로드는 되지 않는 경우), 통신사에서 SIM 카드 사용을 제한했을 가능성이 높습니다. 통신사에 문의하여 제한을 해제하거나 아래와 같이 TTL을 65로 설정한 후 다시 테스트하세요.
    
    ![](https://static.gl-inet.com/docs/router/en/4/faq/cellular_troubleshoot/5.png){class="glboxshadow gl-90-desktop"}
    
    ![](https://static.gl-inet.com/docs/router/en/4/faq/cellular_troubleshoot/6.png){class="glboxshadow gl-90-desktop"}

    통신사에 문의할 때는 장치의 모뎀 이름, IMEI, SIM ICCID, 라우터 모델을 제공하세요.
    
위 방법으로도 문제가 해결되지 않으면 [support@gl-inet.com](mailto:support@gl-inet.com)으로 지원팀에 문의하세요.
