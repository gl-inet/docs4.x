# GL.iNet 라우터에서 USB 모뎀이 정상적으로 작동하지 않는 경우 {#usb-modem-is-not-working-properly-on-glinet-router}

일부 GL.iNet 라우터에는 USB 포트가 있습니다. USB 포트에 USB 모뎀을 연결하여 인터넷 접속을 설정할 수 있으며, 다른 인터넷 연결과 결합하면 Multi-WAN 구성도 구현할 수 있습니다.

하지만 일부 USB 모뎀(예: ZTE F50 Mobile Wi-Fi Hotspot)이 라우터에서 정상적으로 작동하지 않아 네트워크 연결이 자주 끊길 수 있습니다.

이는 라우터의 USB 포트(일반적으로 USB3.0)와 2.4G Wi-Fi 간의 호환성 문제로 인해 발생할 수 있으며, 이로 인해 USB 모뎀 연결이 계속 끊기고 인터넷에 정상적으로 접속하지 못할 수 있습니다.

이 문제를 해결하려면 USB 포트 규격을 USB 3.0에서 USB 2.0으로 전환할 수 있습니다.

GL.iNet 라우터의 관리 패널에 접속하고 **SYSTEM -> Overview -> External Storage**로 이동하세요.

USB Protocol Switch 옵션이 표시됩니다.

![외부 저장소 1](https://static.gl-inet.com/docs/router/en/4/faq/usb_modem_not_working_properly/external_storage_1.png){class="glboxshadow"}

USB 2.0으로 전환하면 아래와 같은 안내가 표시됩니다. Switch를 클릭하여 계속하세요.

![외부 저장소 2](https://static.gl-inet.com/docs/router/en/4/faq/usb_modem_not_working_properly/external_storage_2.png){class="glboxshadow"}

USB 프로토콜이 USB 2.0으로 표시되면 전환이 완료된 것입니다.

![외부 저장소 3](https://static.gl-inet.com/docs/router/en/4/faq/usb_modem_not_working_properly/external_storage_3.png){class="glboxshadow"}

그런 다음 인터넷 연결이 개선되었는지 확인하세요.

---

관련 문서

- [호환 모뎀](../interface_guide/internet_cellular.md#compatible-modems)

---

아직 궁금한 점이 있나요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
