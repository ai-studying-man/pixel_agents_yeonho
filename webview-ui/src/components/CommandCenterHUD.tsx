import type { RefObject } from 'react';

import type { OfficeState } from '../office/engine/officeState.js';
import {
  COMMAND_CENTER_TITLE,
  getCommandRole,
  getKoreanActivityText,
} from '../office/roleUtils.js';
import type { ToolActivity } from '../office/types.js';

interface CommandCenterHUDProps {
  readonly officeState: OfficeState;
  readonly agents: readonly number[];
  readonly agentTools: Record<number, ToolActivity[]>;
  readonly containerRef: RefObject<HTMLDivElement | null>;
}

const TASK_COLUMNS = [
  {
    title: 'TODO',
    items: ['교육장 후보 조사', '세부 견적 요청', '홍보물 시안 기획'],
  },
  {
    title: 'IN_PROGRESS',
    items: ['교재 초안 작성', '교육 커리큘럼 작성', '예산 검토', '교육장 예약 확인'],
  },
  {
    title: 'REVIEW',
    items: ['교재 초안 검토', '예산 보고서 검토'],
  },
  {
    title: 'DONE',
    items: ['회의록 분석', '업무 분배 완료'],
  },
] as const;

function getProgress(agents: readonly number[], officeState: OfficeState): number {
  if (agents.length === 0) return 47;
  const activeCount = agents.filter((id) => officeState.characters.get(id)?.isActive).length;
  return Math.min(92, 54 + activeCount * 14);
}

export function CommandCenterHUD({
  officeState,
  agents,
  agentTools,
  containerRef: _containerRef,
}: CommandCenterHUDProps) {
  void _containerRef;
  const progress = getProgress(agents, officeState);

  return (
    <div className="command-center-hud pointer-events-none" aria-label="방사청 지휘통제실 상황판">
      <header className="command-banner">
        <span className="command-banner__wing" />
        <div>
          <p className="command-banner__eyebrow">방위사업청 지휘통제실</p>
          <h1>{COMMAND_CENTER_TITLE}</h1>
        </div>
        <span className="command-banner__wing" />
      </header>

      <section className="mission-monitor" aria-label="프로젝트 현황">
        <div>
          <p className="command-panel-label">PROJECT PROGRESS</p>
          <strong>{progress}%</strong>
        </div>
        <div className="mission-monitor__bar" aria-hidden="true">
          <span style={{ width: `${progress}%` }} />
        </div>
        <p>정 대령이 전체 진행 상황을 확인하고 있습니다.</p>
      </section>

      <section className="task-board" aria-label="태스크 보드">
        <div className="task-board__title">TASK BOARD</div>
        <div className="task-board__grid">
          {TASK_COLUMNS.map((column) => (
            <article key={column.title} className="task-column">
              <h2>{column.title}</h2>
              <ul>
                {column.items.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            </article>
          ))}
        </div>
      </section>

      <aside className="agent-status-panel" aria-label="에이전트 상태">
        <h2>AGENT STATUS</h2>
        {agents.slice(0, 6).map((id) => {
          const ch = officeState.characters.get(id);
          const role = getCommandRole(id, agents, ch);
          const activity = getKoreanActivityText(ch, agentTools[id]);
          const isActive = ch?.isActive === true;
          const needsPermission =
            ch?.bubbleType === 'permission' || ch?.waitingAwaitingInput === true;

          return (
            <div key={id} className={`agent-status-row ${role.toneClass}`}>
              <span
                className={`agent-status-row__dot ${
                  needsPermission ? 'is-waiting' : isActive ? 'is-active' : 'is-ready'
                }`}
              />
              <div>
                <strong>
                  {role.name} <span>({role.rank})</span>
                </strong>
                <p>{activity}</p>
              </div>
              <span className="agent-status-row__badge">{role.badge}</span>
            </div>
          );
        })}
      </aside>
    </div>
  );
}
