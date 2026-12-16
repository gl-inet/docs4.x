(function () {
    const host = window.location.hostname;
    const isLocalPreview = window.location.protocol === 'file:' ||
        host === 'localhost' ||
        host === '127.0.0.1' ||
        host === '0.0.0.0' ||
        host === '::1' ||
        host === '[::1]';

    if (isLocalPreview) {
        return;
    }

    CookieConsent.run({
    guiOptions: {
        consentModal: {
            layout: "box",
            position: "bottom left",
            equalWeightButtons: true,
            flipButtons: false
        },
        preferencesModal: {
            layout: "box",
            position: "right",
            equalWeightButtons: true,
            flipButtons: false
        }
    },

    categories: {
        necessary: {
            enabled: true,  // this category is enabled by default
            readOnly: true  // this category cannot be disabled
        },
        analytics: {
            services: {}
        },
        chat: {},
        marketing: {}
    },
    cookie: { domain: '.gl-inet.com' },
    language: {
        default: 'ko',
        translations: {
            ko: {
                consentModal: {
                    title: '쿠키 사용 안내',
                    description: '이 웹사이트는 정상적인 작동에 필요한 필수 쿠키와 웹사이트 이용 방식을 파악하기 위한 추적 쿠키를 사용합니다. 추적 쿠키는 동의한 경우에만 설정됩니다. <button type="button" data-cc="c-settings" class="cc-link">직접 선택하기</button>',
                    acceptAllBtn: '모두 허용',
                    acceptNecessaryBtn: '모두 거부',
                    showPreferencesBtn: '항목별 설정 관리'
                },
                preferencesModal: {
                    title: '쿠키 설정',
                    acceptAllBtn: '모두 허용',
                    acceptNecessaryBtn: '모두 거부',
                    savePreferencesBtn: '현재 선택 허용',
                    closeIconLabel: '닫기',
                    sections: [
                        {
                            title: '쿠키 사용 📢',
                            description: '웹사이트의 기본 기능을 제공하고 온라인 이용 경험을 개선하기 위해 쿠키를 사용합니다. 언제든지 각 범주의 쿠키 사용을 허용하거나 거부할 수 있습니다. 쿠키 및 기타 민감한 데이터에 관한 자세한 내용은 <a href="/privacy-policy/" class="cc-link">개인정보 처리방침</a> 전문을 확인하세요.'
                        },
                        {
                            title: '필수 쿠키',
                            description: '이 쿠키는 웹사이트 작동에 필요하며 시스템에서 비활성화할 수 없습니다. 일반적으로 위치에 따른 웹 스토어 연결, 개인정보 설정, 로그인, 양식 작성 등 서비스 요청에 해당하는 작업을 수행할 때만 설정됩니다. 브라우저에서 이 쿠키를 차단하거나 알림을 표시하도록 설정할 수 있지만, 이 경우 사이트의 일부 기능이 작동하지 않습니다. 이 쿠키는 개인을 식별할 수 있는 정보를 저장하지 않습니다.',

                            //this field will generate a toggle linked to the 'necessary' category
                            linkedCategory: 'necessary'
                        },
                        {
                            title: '성능 및 분석',
                            description: '이 쿠키를 통해 방문 횟수와 트래픽 유입 경로를 집계하여 사이트 성능을 측정하고 개선할 수 있습니다. 방문자가 가장 많이 또는 가장 적게 찾는 페이지와 사이트 내 이동 방식을 파악하는 데 도움이 됩니다. 이 쿠키가 수집하는 모든 정보는 집계되므로 익명으로 처리됩니다. 이 쿠키를 허용하지 않으면 사이트 방문 여부를 파악하거나 사이트 성능을 모니터링할 수 없습니다.',
                            linkedCategory: 'analytics'
                        },
                        {
                            title: '채팅 쿠키',
                            description: '이 쿠키는 freshchat 채팅을 통한 원활한 고객 서비스와 사이트 내 기술 지원을 제공하는 데 사용됩니다.',
                            linkedCategory: 'chat'
                        },
                        {
                            title: '광고 및 타기팅 쿠키',
                            description: '이 쿠키는 광고 파트너가 사이트를 통해 설정할 수 있습니다. 광고 파트너는 이 쿠키를 사용하여 관심사 프로필을 만들고 다른 사이트에서 관련 광고를 표시할 수 있습니다. 이 쿠키는 개인정보를 직접 저장하지 않지만 브라우저와 인터넷 장치를 고유하게 식별하는 정보를 기반으로 합니다. 이 쿠키를 허용하지 않으면 관심사에 맞춘 광고가 줄어듭니다.',
                            linkedCategory: 'marketing'
                        },
                        {
                            title: '추가 정보',
                            description: '쿠키 정책과 선택 사항에 대해 궁금한 점이 있으면 <a class="cc-link" href="/contacts/">문의하세요</a>.',
                        }
                    ]
                }
            }
        }
    },

    onConsent: ({ cookie }) => {
        gtag('consent', 'update', {
            'ad_storage': cookie.categories.includes('marketing') ? 'granted' : 'denied',
            'ad_user_data': cookie.categories.includes('marketing') ? 'granted' : 'denied',
            'ad_personalization': cookie.categories.includes('marketing') ? 'granted' : 'denied',
            'analytics_storage': cookie.categories.includes('analytics') ? 'granted' : 'denied',
            'functionality_storage': cookie.categories.includes('necessary') ? 'granted' : 'denied',
            'personalization_storage': cookie.categories.includes('necessary') ? 'granted' : 'denied',
            'security_storage': 'granted',
        });
    },


    onChange: ({ cookie, changedCategories, changedServices }) => {
        console.log(cookie, changedCategories, changedServices)
        gtag('consent', 'update', {
            'ad_storage': cookie.categories.includes('marketing') ? 'granted' : 'denied',
            'ad_user_data': cookie.categories.includes('marketing') ? 'granted' : 'denied',
            'ad_personalization': cookie.categories.includes('marketing') ? 'granted' : 'denied',
            'analytics_storage': cookie.categories.includes('analytics') ? 'granted' : 'denied',
            'functionality_storage': cookie.categories.includes('necessary') ? 'granted' : 'denied',
            'personalization_storage': cookie.categories.includes('necessary') ? 'granted' : 'denied',
            'security_storage': 'granted',
        });
    }
    });
})();
