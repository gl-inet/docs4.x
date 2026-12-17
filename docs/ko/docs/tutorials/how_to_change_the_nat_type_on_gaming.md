# 게임용 NAT 유형 변경 방법 {#how-to-change-the-nat-type-on-gaming}

일부 게임 개발사는 더 나은 NAT 유형을 사용하기 위해 라우터에서 UPnP를 활성화할 것을 권장합니다. 하지만 UPnP에는 잠재적인 보안 위험이 있습니다.

라우터에서 DMZ 또는 포트 포워딩을 구성하여 같은 목적을 달성할 수 있습니다. 두 기능 중 하나를 활성화하기 전에 작동 방식과 관련 보안 위험을 반드시 이해하세요.

## 게임 IP 주소 확인 {#check-your-game-ip}

먼저 라우터에 로그인하고 Client 목록으로 이동하여 게임에 할당된 IP 주소를 확인하세요. 다음 설정에서 이 IP 주소를 사용해야 합니다.

![게임에 할당된 IP 주소](https://static.gl-inet.com/docs/router/en/4/tutorials/gamling/gameip.png){class="glboxshadow"}

## 방법 1. DMZ {#method-1-dmz}

**Network** -> **Port Forwarding**으로 이동하여 게임 IP 주소로 DMZ를 활성화하세요.

![게임 IP 주소로 DMZ 활성화](https://static.gl-inet.com/docs/router/en/4/tutorials/gamling/dmzgame.png){class="glboxshadow"}

## 방법 2. 포트 포워딩 {#method-2-port-forward}

**Network** -> **Port Forwarding**으로 이동하여 게임 IP 주소로 필요한 포트를 추가하세요.

![포트 입력](https://static.gl-inet.com/docs/router/en/4/tutorials/gamling/inputport.png){class="glboxshadow"}

다음은 PS5용 포트 포워딩의 예입니다.

UDP 3074, 3478-3479

TCP 1935, 3478-3480

![PS5 포트 포워딩](https://static.gl-inet.com/docs/router/en/4/tutorials/gamling/ps5port.png){class="glboxshadow"}

Xbox 포트

UDP 88, 3074

TCP 3074

일부 게임에서는 다른 포트도 포워딩해야 할 수 있습니다. 자세한 내용은 [더 나은 게임 환경을 위한 라우터 포트 포워딩 방법](https://portforward.com/games/){target="_blank"}을 참고하세요.

## Full Cone NAT {#full-cone-nat}

Full Cone NAT를 활성화하여 지연 시간을 개선할 수 있습니다. 이 기능은 펌웨어 v4.5부터 사용할 수 있습니다.

필요한 경우 **Network** -> **NAT Settings**로 이동하여 **Full Cone NAT**를 활성화한 다음 **Apply**를 클릭하세요.

![Full Cone NAT 설정](https://static.gl-inet.com/docs/router/en/4/tutorials/gamling/conenat.png){class="glboxshadow"}

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
