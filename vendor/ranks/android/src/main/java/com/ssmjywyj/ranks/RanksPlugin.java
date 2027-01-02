package com.ssmjywyj.ranks;

import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.google.android.gms.games.PlayGames;
import com.google.android.gms.games.PlayGamesSdk;

/** Play 게임즈 순위판. 게임 번호(game_services_project_id)가 비어 있으면 아무 일도 하지 않는다. */
@CapacitorPlugin(name = "Ranks")
public class RanksPlugin extends Plugin {
    private boolean on = false;

    @Override
    public void load() {
        int id = getContext().getResources().getIdentifier("game_services_project_id", "string", getContext().getPackageName());
        on = id != 0 && getContext().getString(id).matches("\\d{6,}");
        if (on) PlayGamesSdk.initialize(getContext());
    }

    private void done(PluginCall call, boolean ok) { JSObject r = new JSObject(); r.put("ok", ok); call.resolve(r); }

    @PluginMethod
    public void signIn(PluginCall call) {
        if (!on) { done(call, false); return; }
        PlayGames.getGamesSignInClient(getActivity()).isAuthenticated().addOnCompleteListener(t -> {
            if (t.isSuccessful() && t.getResult().isAuthenticated()) { done(call, true); return; }
            if (!Boolean.TRUE.equals(call.getBoolean("ask", false))) { done(call, false); return; }
            PlayGames.getGamesSignInClient(getActivity()).signIn().addOnCompleteListener(s -> done(call, s.isSuccessful() && s.getResult().isAuthenticated()));
        });
    }

    @PluginMethod
    public void submit(PluginCall call) {
        String board = call.getString("board", "");
        Double score = call.getDouble("score");
        if (!on || board.isEmpty() || score == null || score < 0 || score >= 9e15) { done(call, false); return; }
        PlayGames.getLeaderboardsClient(getActivity()).submitScoreImmediate(board, score.longValue()).addOnCompleteListener(t -> done(call, t.isSuccessful()));
    }

    @PluginMethod
    public void show(PluginCall call) {
        String board = call.getString("board", "");
        if (!on || board.isEmpty()) { done(call, false); return; }
        PlayGames.getLeaderboardsClient(getActivity()).getLeaderboardIntent(board).addOnCompleteListener(t -> {
            if (t.isSuccessful()) getActivity().startActivityForResult(t.getResult(), 9101);
            done(call, t.isSuccessful());
        });
    }
}
