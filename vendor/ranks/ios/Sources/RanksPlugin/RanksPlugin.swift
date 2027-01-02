import Capacitor
import GameKit

/// Game Center 순위판. 로그인은 사용자가 순위 버튼을 눌렀거나 전에 로그인했을 때만 부른다.
@objc(RanksPlugin)
public class RanksPlugin: CAPPlugin, CAPBridgedPlugin, GKGameCenterControllerDelegate {
    public let identifier = "RanksPlugin"
    public let jsName = "Ranks"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "signIn", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "submit", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "show", returnType: CAPPluginReturnPromise)
    ]
    private var waiting: [CAPPluginCall] = []
    private var started = false

    @objc func signIn(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            if GKLocalPlayer.local.isAuthenticated { call.resolve(["ok": true]); return }
            // 한 번 거절하면 iOS가 창을 다시 띄우지 않으므로 바로 답한다
            if self.started && self.waiting.isEmpty { call.resolve(["ok": false]); return }
            self.waiting.append(call)
            if self.started { return }
            self.started = true
            GKLocalPlayer.local.authenticateHandler = { [weak self] view, _ in
                DispatchQueue.main.async {
                    guard let self = self else { return }
                    if let view = view { self.bridge?.viewController?.present(view, animated: true); return }
                    let calls = self.waiting
                    self.waiting = []
                    calls.forEach { $0.resolve(["ok": GKLocalPlayer.local.isAuthenticated]) }
                }
            }
        }
    }

    @objc func submit(_ call: CAPPluginCall) {
        guard GKLocalPlayer.local.isAuthenticated, let board = call.getString("board"), let score = call.getDouble("score"), score >= 0, score < 9e15 else { call.resolve(["ok": false]); return }
        GKLeaderboard.submitScore(Int(score), context: 0, player: GKLocalPlayer.local, leaderboardIDs: [board]) { error in call.resolve(["ok": error == nil]) }
    }

    @objc func show(_ call: CAPPluginCall) {
        guard let board = call.getString("board") else { call.resolve(["ok": false]); return }
        DispatchQueue.main.async {
            guard GKLocalPlayer.local.isAuthenticated, let root = self.bridge?.viewController else { call.resolve(["ok": false]); return }
            let view = GKGameCenterViewController(leaderboardID: board, playerScope: .global, timeScope: .allTime)
            view.gameCenterDelegate = self
            root.present(view, animated: true) { call.resolve(["ok": true]) }
        }
    }

    public func gameCenterViewControllerDidFinish(_ view: GKGameCenterViewController) { view.dismiss(animated: true) }
}
